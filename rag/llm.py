import requests
from config import OLLAMA_URL, OLLAMA_MODEL

def ask_ollama(question: str, context_chunks: list[dict]) -> dict:
    context = "\n\n".join([
        f"[From: {c['source']}]\n{c['text']}"
        for c in context_chunks
    ])

    prompt = f"""You are a helpful study assistant. Answer using ONLY the notes below.
If the answer isn't in the notes, say "I couldn't find this in your notes."

--- NOTES ---
{context}
--- END ---

Question: {question}
Answer:"""

    response = requests.post(OLLAMA_URL, json={
        "model":  OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,      # less creative = faster + more factual
            "num_predict": 300,      # limit response length — key speed fix!
            "top_k": 20,             # faster token selection
            "top_p": 0.8
        }
    })

    answer  = response.json().get("response", "Sorry, something went wrong.")
    sources = list({c["source"] for c in context_chunks})
    return {"answer": answer.strip(), "sources": sources}