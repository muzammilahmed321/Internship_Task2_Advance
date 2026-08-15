from pathlib import Path

from rag.document_loader import DocumentLoader
from rag.text_splitter import TextSplitter
from rag.vectorstore import VectorStore


def run_ingestion():
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    DATA_DIR = BASE_DIR / "data"

    print("INGESTION: LOADING DOCUMENTS")
    print(f"Data directory: {DATA_DIR}")

    loader = DocumentLoader(DATA_DIR)
    documents = loader.load_all_documents()
    print(f"Loaded {loader.get_document_count(documents)} document(s)/page(s)")

    if not documents:
        print("No documents found. Check your data/ subfolders (pdf, docx, txt, xlsx).")
        return

    print("INGESTION: SPLITTING INTO CHUNKS")

    splitter = TextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_document(documents)
    print(f"Created {splitter.count_chunks(chunks)} chunk(s)")

    print("INGESTION: EMBEDDING INTO CHROMADB")

    vector_store = VectorStore()

    before = vector_store.get_collection_count()
    print(f"Chunks in collection before ingestion: {before}")

    vector_store.add_documents(chunks)

    after = vector_store.get_collection_count()
    print(f"Chunks in collection after ingestion: {after}")

    print("INGESTION COMPLETE")


if __name__ == "__main__":
    run_ingestion()