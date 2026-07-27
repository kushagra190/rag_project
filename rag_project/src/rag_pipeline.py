from src.ingest import build_chunks
from src.embeddings import embed_texts
from src.vector_store import build_index
from src.retriever import retrieve
from src.generate import generate_answer


def ingest_pipeline(data_dir=None):
    chunks = build_chunks(data_dir) if data_dir else build_chunks()
    texts = [c["text"] for c in chunks]
    vectors = embed_texts(texts)
    build_index(vectors, chunks)
    return len(chunks)


def query_pipeline(question, top_k=None):
    chunks = retrieve(question, top_k) if top_k else retrieve(question)
    answer = generate_answer(question, chunks)
    return answer, chunks
