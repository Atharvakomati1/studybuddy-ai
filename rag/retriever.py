from rag.embedder import get_collection
from config import TOP_K_RESULTS

def retrieve(question: str) -> list[dict]:
    """
    Searches ChromaDB for the top K chunks most relevant to the question.
    Returns list of dicts: [{ "text": "...", "source": "filename.pdf" }, ...]
    """
    collection = get_collection()

    results = collection.query(
        query_texts=[question],
        n_results=TOP_K_RESULTS,
        include=["documents", "metadatas"]
    )

    # Zip documents + metadata into clean dicts
    chunks = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        chunks.append({
            "text":   doc,
            "source": meta["source"]
        })

    return chunks