<div align="center">

<img src="static/favicon.svg" width="64" height="64" alt="StudyBuddy AI Logo">

# StudyBuddy AI

### Your personal offline AI study assistant — powered by RAG

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6B35?style=flat)](https://trychroma.com)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?style=flat)](https://ollama.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat)](LICENSE)

[Features](#-features) • [Demo](#-demo) • [Tech Stack](#-tech-stack) • [Setup](#-setup) • [How It Works](#-how-it-works)

</div>

---

## 🚀 What is StudyBuddy AI?

StudyBuddy AI lets students **upload their own notes** (PDF or TXT) and chat with them using a locally-running AI model. Unlike ChatGPT, it answers **only from your notes**, works **100% offline**, costs **zero rupees**, and never sends your data to any external server.

Built on **RAG (Retrieval-Augmented Generation)** architecture — the same technology used by Google, Notion AI, and Perplexity.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **AI Chat** | Ask anything — get answers sourced from your own notes |
| 📚 **Multi-file Upload** | Upload your entire semester's notes at once |
| 🔍 **Source Highlighting** | Every answer shows exactly which file it came from |
| 🧠 **Smart Summary** | One-click structured + paragraph summary of all notes |
| 🃏 **Flashcard Mode** | Auto-generated flip cards with 3D animation |
| ❓ **Quiz Mode** | Auto-generated MCQs with explanations and scoring |
| 🔒 **100% Offline** | No API keys, no internet, no data leaks |
| ⚡ **Zero Cost** | Runs on your laptop using free open-source models |

---

## 🛠 Tech Stack

**Backend**
- `Python 3.10+` — core language
- `Flask` — web framework and REST API
- `LangChain` — document chunking pipeline
- `ChromaDB` — local vector database for semantic search
- `Sentence Transformers` — text embedding model (all-MiniLM-L6-v2)
- `PyMuPDF` — PDF text extraction
- `Ollama` — local LLM runtime (Mistral 7B / phi3:mini)

**Frontend**
- `Vanilla JS` — fetch API, DOM, markdown renderer
- `Custom CSS` — dark theme, 3D flip animations, responsive layout
- `Jinja2` — HTML templating

**AI / ML Concepts**
- RAG (Retrieval-Augmented Generation)
- Vector embeddings (384-dimensional)
- Cosine similarity search
- Prompt engineering
- Local LLM inference

---

## 📸 Demo

> Upload your notes → Ask anything → Get answers with sources
Student: What are the four conditions for deadlock?
StudyBuddy: The four Coffman conditions are:

Mutual exclusion
Hold and wait
No preemption
Circular wait

📄 Source: OS_unit3_notes.pdf

---

## ⚙️ Setup

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/download) installed

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/studybuddy-ai.git
cd studybuddy-ai
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Pull an AI model
```bash
ollama pull phi3:mini           # fast (recommended)
# or
ollama pull mistral             # more accurate, slower
```

### 5. Run Ollama
```bash
ollama serve
```

### 6. Run the app
```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## 📦 Requirements

Save this as `requirements.txt` in your project:
flask
pymupdf
langchain
langchain-text-splitters
langchain-community
chromadb
sentence-transformers
requests
python-dotenv

---

## 🧠 How It Works
Upload Notes          Ask a Question
│                      │
▼                      ▼
Extract Text          Embed Question
(PyMuPDF)            (MiniLM model)
│                      │
▼                      ▼
Chunk Text            Search ChromaDB
(LangChain)          (cosine similarity)
│                      │
▼                      ▼
Embed Chunks          Top 3 Chunks
(MiniLM model)       (most relevant)
│                      │
▼                      ▼
Store Vectors ────► Build Prompt
(ChromaDB)           + Send to Ollama
│
▼
Answer + Sources
shown in chat UI

---

## 📁 Project Structure
studybuddy/
├── app.py                  # Flask routes
├── config.py               # Settings
├── requirements.txt        # Dependencies
├── rag/
│   ├── loader.py           # PDF/TXT extraction
│   ├── chunker.py          # Text splitting
│   ├── embedder.py         # ChromaDB storage
│   ├── retriever.py        # Semantic search
│   └── llm.py              # Ollama integration
├── templates/
│   ├── base.html
│   ├── index.html          # Upload page
│   ├── chat.html           # Chat interface
│   ├── quiz.html           # MCQ quiz
│   ├── summary.html        # Smart summary
│   └── flashcards.html     # Flip cards
└── static/
└── favicon.svg

---

## 🎓 Built By

**Atharva** — Diploma in Computer Engineering
> Built as a portfolio project demonstrating RAG architecture, local LLM integration, and full-stack Python web development.

---

<div align="center">
⭐ Star this repo if you found it useful!
</div>