import os
import pickle
import faiss
import numpy as np
from src.config import INDEX_PATH, META_PATH, VECTOR_DB_DIR


def build_index(vectors, metadata):
    os.makedirs(VECTOR_DB_DIR, exist_ok=True)
    dim = vectors.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(vectors.astype(np.float32))
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)
    return index


def load_index():
    if not os.path.exists(INDEX_PATH) or not os.path.exists(META_PATH):
        raise FileNotFoundError("Index not found. Run ingestion first.")
    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH, "rb") as f:
        metadata = pickle.load(f)
    return index, metadata


def search(index, metadata, query_vector, top_k):
    distances, indices = index.search(query_vector.astype(np.float32), top_k)
    results = []
    for idx, dist in zip(indices[0], distances[0]):
        if idx == -1:
            continue
        item = metadata[idx].copy()
        item["score"] = float(dist)
        results.append(item)
    return results
