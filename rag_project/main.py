import argparse
from src.rag_pipeline import ingest_pipeline, query_pipeline


def main():
    parser = argparse.ArgumentParser(description="Basic RAG CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("ingest", help="Build vector index from documents in data/sample_docs")

    ask_parser = sub.add_parser("ask", help="Ask a question")
    ask_parser.add_argument("question", type=str)

    args = parser.parse_args()

    if args.command == "ingest":
        n = ingest_pipeline()
        print(f"Indexed {n} chunks.")

    elif args.command == "ask":
        answer, chunks = query_pipeline(args.question)
        print("\nAnswer:\n" + answer)
        print("\nRetrieved chunks:")
        for c in chunks:
            print(f"- [{c['source']}] score={c['score']:.4f}")


if __name__ == "__main__":
    main()
