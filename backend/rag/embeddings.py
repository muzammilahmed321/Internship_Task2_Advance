from langchain_huggingface import HuggingFaceEmbeddings

class EmbeddingModel:
    #Wraps a local sentence-transformers model for embedding chunks and queries.

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.embeddings = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )

    def get_embeddings(self):
        return self.embeddings

    def embed_query(self, text: str):
        return self.embeddings.embed_query(text)

    def embed_documents(self, texts: list[str]):
        return self.embeddings.embed_documents(texts)