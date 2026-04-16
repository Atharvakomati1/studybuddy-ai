import os

UPLOAD_FOLDER    = "uploads/"
CHROMA_DB_PATH   = "chroma_store/"   # where ChromaDB saves vectors on disk
OLLAMA_MODEL     = "phi3:mini"          # swap to "llama3" anytime
OLLAMA_URL       = "http://localhost:11434/api/generate"
CHUNK_SIZE       = 500                # words per chunk
CHUNK_OVERLAP    = 50                 # overlap so context isn't lost at edges
TOP_K_RESULTS    = 3                  # how many chunks to retrieve per question
EMBED_MODEL      = "all-MiniLM-L6-v2" # free, fast, runs offline