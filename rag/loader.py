import fitz   # PyMuPDF — fitz is its import name, not pymupdf
import os

def load_file(filepath: str) -> str:
    """
    Reads a PDF or TXT file and returns all its text as a single string.
    """
    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".pdf":
        return _read_pdf(filepath)
    elif ext == ".txt":
        return _read_txt(filepath)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

def _read_pdf(filepath: str) -> str:
    text = ""
    doc = fitz.open(filepath)           # open the PDF
    for page in doc:
        text += page.get_text()         # extract text page by page
    doc.close()
    return text.strip()

def _read_txt(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().strip()
    
if __name__ == "__main__":
    # Drop any PDF into uploads/ and test
    print(load_file("../uploads/test.pdf")[:500])