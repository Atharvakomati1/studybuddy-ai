import chromadb
from chromadb.utils import embedding_functions
from config import CHROMA_DB_PATH, EMBED_MODEL

# Set up the embedding model (runs offline)
embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name=EMBED_MODEL
)

# Connect to (or create) the local ChromaDB database
client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

def get_collection():
    #Returns the ChromaDB collection (like a table in a database).
    return client.get_or_create_collection(
        name="studybuddy",
        embedding_function=embed_fn
    )

def store_chunks(chunks: list[dict]):
    """
    Takes chunks from chunker.py and stores them in ChromaDB.
    Each chunk gets: an ID, its text, and metadata (source filename).
    """
    collection = get_collection()

    # ChromaDB needs IDs, documents, and metadata as separate lists
    ids       = [f"chunk_{i}_{c['source']}" for i, c in enumerate(chunks)]
    documents = [c["text"]   for c in chunks]
    metadatas = [{"source": c["source"]} for c in chunks]

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )
    print(f"[embedder] Stored {len(chunks)} chunks in ChromaDB")

# CORRECT — checks first, then deletes safely
def clear_collection():
    try:
        client.delete_collection("studybuddy")
        print("[embedder] ChromaDB cleared")
    except Exception:
        print("[embedder] No existing collection found, starting fresh")