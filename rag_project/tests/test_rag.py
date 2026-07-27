import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ingest import chunk_text
from src.rag_pipeline import ingest_pipeline, query_pipeline


def test_chunk_text():
    text = " ".join(["word"] * 1000)
    chunks = chunk_text(text, chunk_size=500, overlap=50)
    assert len(chunks) > 1


def test_ingest_and_query():
    n = ingest_pipeline()
    assert n > 0
    answer, chunks = query_pipeline("What is RAG?")
    assert len(chunks) > 0
    assert isinstance(answer, str)


if __name__ == "__main__":
    test_chunk_text()
    test_ingest_and_query()
    print("All tests passed.")
