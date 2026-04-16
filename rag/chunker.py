from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text: str, source_name: str) -> list[dict]:
    """
    Splits text into overlapping chunks.
    Returns a list of dicts: [{ "text": "...", "source": "filename" }, ...]
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ".", " "]  # tries to split at paragraphs first
    )

    raw_chunks = splitter.split_text(text)

    # Attach the source filename to each chunk — this powers source highlighting!
    chunks = [
        {"text": chunk, "source": source_name}
        for chunk in raw_chunks
    ]

    print(f"[chunker] '{source_name}' → {len(chunks)} chunks created")
    return chunks