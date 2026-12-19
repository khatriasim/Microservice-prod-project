from sentence_transformers import SentenceTransformer

class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer("intfloat/e5-small-v2")

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        prepared_texts = [
            f"passage:{text}" for text in texts
        ]

        embeddings = self.model.encode(
            prepared_texts,
            normalize_embeddings=True
        )
        return embeddings.tolist()

    def embed_query(self, query:str) -> list[float]:
        prepared_query = f"query : {query}"

        embedding = self.model.encode(
            prepared_query,
            normalize_embeddings=True
        )
        return embedding.tolist()