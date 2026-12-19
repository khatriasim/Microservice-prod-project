
from estatehub_ai.rag.embeddings import EmbeddingService

embedding_service = EmbeddingService()

texts = [
    "EstateHub is a real estate platform.",
    "Users can search for properties.",
    "Agents can create property listings."
]

embeddings = embedding_service.embed_documents(texts)

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First embedding:", embeddings[0][:10])

query = "How can users find houses?"

query_embedding = embedding_service.embed_query(query)

print("\nQuery embedding dimensions:", len(query_embedding))
print("Query embedding:", query_embedding[:10])
