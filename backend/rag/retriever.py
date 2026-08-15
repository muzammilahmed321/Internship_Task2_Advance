from rag.vectorstore import VectorStore


class Retriever:
    """
    Handles retrieval of relevant document chunks
    from the vector store.
    """

    def __init__(self, k: int = 4):
        self.vector_store = VectorStore()
        self.k = k

    def get_relevant_chunks(
        self,
        query: str,
        k: int | None = None,
        source_filter: str | None = None,
    ):
        """
        Retrieve relevant chunks for a user query.
        """

        retriever = self.vector_store.as_retriever(
            k=k or self.k,
            source_filter=source_filter,
        )

        return retriever.invoke(query)

    def format_context(self, docs: list) -> str:
        """
        Combine retrieved chunks into a single context string
        with source information.
        """

        if not docs:
            return ""

        parts = []

        for doc in docs:
            source = doc.metadata.get(
                "source",
                "unknown",
            )

            parts.append(
                f"[Source: {source}]\n"
                f"{doc.page_content}"
            )

        return "\n\n---\n\n".join(parts)