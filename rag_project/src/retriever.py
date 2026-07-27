from src.embeddings import embed_texts
from src.vector_store import load_index, search
from src.config import TOP_K


def retrieve(query, top_k=TOP_K):
    index, metadata = load_index()
    query_vector = embed_texts([query])
    results = search(index, metadata, query_vector, top_k)
    return results
