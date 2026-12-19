from estatehub_ai.rag.embeddings import EmbeddingService
from estatehub_ai.rag.vector_store import VectorStore

class Retriever:
    def __init__(self):
        self.embedding_service = EmbeddingService
        self.vector_store = VectorStore()

    def retrive(self, query: str, top_k: int = 3):
        query_embedding = self.embedding_service.embed_query(query)
        results = self.vector_store.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        return results