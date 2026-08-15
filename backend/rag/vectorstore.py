from pathlib import Path

from langchain_chroma import Chroma

from rag.embeddings import EmbeddingModel


class VectorStore:
    """
    Manages ChromaDB for document storage
    and similarity-based retrieval.
    """

    def __init__(
        self,
        persist_dir: str = "chroma_db",
        collection_name: str = "student_docs",
    ):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.persist_dir = self.base_dir / persist_dir
        self.collection_name = collection_name

        self.persist_dir.mkdir(parents=True, exist_ok=True)

        self.embedding_model = EmbeddingModel()

        self.store = Chroma(
            collection_name=self.collection_name,
            embedding_function=self.embedding_model.get_embeddings(),
            persist_directory=str(self.persist_dir),
        )

        print(f"ChromaDB path: {self.persist_dir}")
        print(f"Collection: {self.collection_name}")

    def add_documents(self, chunks: list, batch_size: int = 100):
        """Add document chunks to ChromaDB in batches, with progress output."""

        if not chunks:
            print("No chunks to add.")
            return []

        all_ids = []
        total = len(chunks)

        for start in range(0, total, batch_size):
            batch = chunks[start:start + batch_size]
            ids = self.store.add_documents(batch)
            all_ids.extend(ids)

            done = min(start + batch_size, total)
            print(f"Embedded {done}/{total} chunks...")

        print(f"Added {len(chunks)} chunks to ChromaDB.")

        return all_ids

    def as_retriever(
        self,
        k: int = 4,
        source_filter: str | None = None,
    ):
        search_kwargs = {"k": k}

        if source_filter:
            search_kwargs["filter"] = {"source": source_filter}

        return self.store.as_retriever(search_kwargs=search_kwargs)

    def similarity_search(self, query: str, k: int = 4):
        return self.store.similarity_search(query, k=k)

    def test_search(self, query: str, k: int = 4):
        docs = self.similarity_search(query=query, k=k)

        
        print(f"QUERY: {query}")
        print(f"DOCUMENTS FOUND: {len(docs)}")
       

        for i, doc in enumerate(docs, start=1):
            source = doc.metadata.get("source", "unknown")
            print(f"\n--- DOCUMENT {i} ---")
            print(f"SOURCE: {source}")
            print("CONTENT:")
            print(doc.page_content[:500])

        return docs

    def get_collection_count(self):
        return self.store._collection.count()

    def delete_collection(self):
        self.store.delete_collection()
        print(f"Deleted ChromaDB collection: {self.collection_name}")