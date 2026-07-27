import os
from pypdf import PdfReader
from src.config import DATA_DIR, CHUNK_SIZE, CHUNK_OVERLAP


def load_documents(data_dir=DATA_DIR):
    docs = []
    for fname in os.listdir(data_dir):
        fpath = os.path.join(data_dir, fname)
        if fname.endswith(".txt"):
            with open(fpath, "r", encoding="utf-8") as f:
                docs.append({"source": fname, "text": f.read()})
        elif fname.endswith(".pdf"):
            reader = PdfReader(fpath)
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
            docs.append({"source": fname, "text": text})
    return docs


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def build_chunks(data_dir=DATA_DIR):
    documents = load_documents(data_dir)
    all_chunks = []
    for doc in documents:
        for chunk in chunk_text(doc["text"]):
            all_chunks.append({"source": doc["source"], "text": chunk})
    return all_chunks
