# Basic RAG Project

A minimal Retrieval-Augmented Generation pipeline using open-source, local tools only — no paid API required.

## Stack
- Embeddings: `sentence-transformers` (all-MiniLM-L6-v2), runs locally, free
- Vector store: FAISS
- LLM: Groq API (e.g. `llama-3.3-70b-versatile`), free tier, very fast inference — falls back to showing raw context if no API key is set

## Folder Structure
```
rag_project/
├── data/sample_docs/     # put your .txt or .pdf files here
├── src/
│   ├── config.py         # env-based settings
│   ├── ingest.py         # load + chunk documents
│   ├── embeddings.py     # embedding model wrapper
│   ├── vector_store.py   # FAISS index build/load/search
│   ├── retriever.py      # query -> top-k chunks
│   ├── generate.py       # prompt + Ollama call
│   └── rag_pipeline.py   # ties ingest + query together
├── vector_db/            # generated FAISS index + metadata
├── tests/test_rag.py
├── main.py               # CLI
├── requirements.txt
└── .env.example
```

## Setup
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Get a free API key from https://console.groq.com/keys, then put it in `.env`:
```
GROQ_API_KEY=gsk_your_key_here
```

Without a key, `main.py ask` still works and shows the retrieved context, just without an LLM-generated answer.

## Usage
```bash
# 1. Build the index from files in data/sample_docs/
python main.py ingest

# 2. Ask questions
python main.py ask "What is RAG?"
```

## Adding your own documents
Drop `.txt` or `.pdf` files into `data/sample_docs/`, then re-run `python main.py ingest`.

## Notes
- Without `GROQ_API_KEY` set, `generate.py` still returns the retrieved context so retrieval can be tested independently of the LLM.
- Swap `EMBEDDING_MODEL` or `GROQ_MODEL` in `.env` to change models. See https://console.groq.com/docs/models for available Groq models.
- Groq's free tier has rate limits per model — check current limits at https://console.groq.com/docs/rate-limits.
