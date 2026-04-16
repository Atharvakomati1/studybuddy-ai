from flask import Flask, render_template, request, jsonify
from config import UPLOAD_FOLDER
from rag.loader import load_file
from rag.chunker import chunk_text
from rag.embedder import store_chunks, clear_collection
from rag.retriever import retrieve
from rag.llm import ask_ollama
from config import UPLOAD_FOLDER, OLLAMA_MODEL
import os, requests as req, json, re

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def clean_json_response(raw, kind="array"):
    """Cleans up messy LLM JSON output."""
    raw = raw.strip()
    # Remove markdown code fences
    raw = re.sub(r'^```(?:json)?', '', raw).strip()
    raw = re.sub(r'```$', '', raw).strip()
    # Find the JSON structure
    if kind == "array":
        match = re.search(r'\[.*\]', raw, re.DOTALL)
    else:
        match = re.search(r'\{.*\}', raw, re.DOTALL)
    if not match:
        return None
    clean = match.group()
    # Fix trailing commas
    clean = re.sub(r',\s*]', ']', clean)
    clean = re.sub(r',\s*}', '}', clean)
    return clean

# ── Route 1: Home / Upload page ──
@app.route('/')
def home():
    return render_template('index.html')

# ── Route 2: Handle file upload ──
@app.route('/upload', methods=['POST'])
def upload():
    files = request.files.getlist('notes')
    clear_collection()
    for file in files:
        path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(path)
        text   = load_file(path)
        chunks = chunk_text(text, file.filename)
        store_chunks(chunks)
    return jsonify({'status': 'success', 'message': f'{len(files)} file(s) processed!'})

# ── Route 3: Chat page ──
@app.route('/chat')
def chat_page():
    return render_template('chat.html')

# ── Route 4: Handle chat messages ──
@app.route('/ask', methods=['POST'])
def ask():
    data     = request.get_json()
    question = data.get('question', '')
    chunks   = retrieve(question)
    result   = ask_ollama(question, chunks)
    return jsonify(result)

# ── Route 5: Quiz page ──
@app.route('/quiz')
def quiz_page():
    return render_template('quiz.html')

@app.route('/summary')
def summary_page():
    return render_template('summary.html')

@app.route('/summary/generate', methods=['POST'])
def generate_summary():
    # Reduce to just 2 chunks — less context = cleaner output
    chunks  = retrieve("main topics key concepts definitions important points")
    chunks  = chunks[:2]                                    # ← add this limit
    context = "\n\n".join([c['text'] for c in chunks])     # ← remove all_chunks

    prompt = f"""Summarize these study notes as a JSON object.
Return ONLY valid JSON, no markdown, no extra text:
{{
  "title": "Topic name",
  "sections": [
    {{"heading": "Heading 1", "bullets": ["Point 1", "Point 2"]}},
    {{"heading": "Heading 2", "bullets": ["Point 1", "Point 2"]}}
  ],
  "paragraph": "2-3 sentence overview."
}}

Notes: {context}"""

    try:
        response = req.post("http://localhost:11434/api/generate", json={
            "model":  OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,      
                "num_predict": 800,      
                "top_k": 10,
                "top_p": 0.5
            }
        })

        raw     = response.json().get("response", "{}")
        clean   = clean_json_response(raw, kind="object")
        summary = json.loads(clean) if clean else {}
        return jsonify(summary)

    except json.JSONDecodeError as e:
        print(f"[summary] JSON error: {e}")
        return jsonify({"error": "Model returned invalid JSON"})
    except Exception as e:
        print(f"[summary] Error: {e}")
        return jsonify({"error": str(e)})

@app.route('/flashcards')
def flashcards_page():
    return render_template('flashcards.html')

@app.route('/flashcards/generate', methods=['POST'])
def generate_flashcards():
    count   = request.get_json().get('count', 8)
    chunks  = retrieve("key terms definitions concepts formulas")
    chunks  = chunks[:3]
    context = "\n\n".join([c['text'] for c in chunks])

    prompt = f"""Generate {count} flashcards from these study notes.
Return ONLY a valid JSON array, no extra text:
[{{"front":"Term or question here","back":"Definition or answer here","source":"filename"}}]

Notes: {context}"""

    try:
        response = req.post("http://localhost:11434/api/generate", json={
            "model":   OLLAMA_MODEL,
            "prompt":  prompt,
            "stream":  False,
            "options": {"temperature": 0.3, "num_predict": 600, "top_k": 20}
        })

        raw   = response.json().get("response", "[]")
        clean = clean_json_response(raw, kind="array")
        cards = json.loads(clean) if clean else []
        return jsonify({"cards": cards})

    except json.JSONDecodeError as e:
        print(f"[flashcards] JSON error: {e}")
        return jsonify({"cards": [], "error": "Model returned invalid JSON"})
    except Exception as e:
        print(f"[flashcards] Error: {e}")
        return jsonify({"cards": [], "error": str(e)})

# ── Route 6: Generate quiz questions ──
@app.route('/quiz/generate', methods=['POST'])
def generate_quiz():
    data       = request.get_json()
    count      = data.get('count', 5)
    difficulty = data.get('difficulty', 'medium')

    chunks  = retrieve("key concepts important topics definitions")
    chunks  = chunks[:2]
    context = "\n\n".join([c['text'] for c in chunks])

    prompt = f"""Generate {count} MCQ questions from these notes at {difficulty} level.
RULES:
- Return ONLY a JSON array, nothing else
- No markdown, no backticks, no explanation
- Each item must have: question, options (4 items), answer (0-3 index), explanation, source

Example of exact format:
[{{"question":"What is X?","options":["A","B","C","D"],"answer":0,"explanation":"Because A.","source":"notes.pdf"}}]

Now generate {count} questions from:
{context}"""

    try:
        response = req.post("http://localhost:11434/api/generate", json={
            "model":  OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,    
                "num_predict": 1200,
                "top_k": 10,
                "top_p": 0.5
            }
        })

        raw = response.json().get("response", "[]")

        # Step 1: strip markdown code fences if model added them
        raw = raw.strip()
        raw = re.sub(r'^```(?:json)?', '', raw).strip()
        raw = re.sub(r'```$', '', raw).strip()

        # Step 2: extract just the JSON array
        match = re.search(r'\[.*\]', raw, re.DOTALL)
        if not match:
            return jsonify({"questions": [], "error": "No JSON array found"})

        clean = match.group()

        # Step 3: fix common model mistakes
        clean = re.sub(r',\s*]', ']', clean)   # trailing commas
        clean = re.sub(r',\s*}', '}', clean)   # trailing commas in objects

        questions = json.loads(clean)
        return jsonify({"questions": questions})

    except json.JSONDecodeError as e:
        print(f"[quiz] JSON parse error: {e}")
        print(f"[quiz] Raw output was: {raw[:300]}")
        return jsonify({"questions": [], "error": "Model returned invalid JSON"})
    except Exception as e:
        print(f"[quiz] Unexpected error: {e}")
        return jsonify({"questions": [], "error": str(e)})

# ── Run ──
if __name__ == '__main__':
    app.run(debug=True)