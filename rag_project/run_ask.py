import os
os.environ["SAFETENSORS_DISABLE_MMAP"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

import sys
from src.rag_pipeline import query_pipeline

question = sys.argv[1] if len(sys.argv) > 1 else "What is RAG?"

answer, chunks = query_pipeline(question)
print("\nAnswer:\n" + answer)
print("\nRetrieved chunks:")
for c in chunks:
    print(f"- [{c['source']}] score={c['score']:.4f}")
