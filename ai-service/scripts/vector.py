
from estatehub_ai.rag.document_loader import load_all_documents
from estatehub_ai.rag.text_splitter import split_documents
from estatehub_ai.rag.embeddings import EmbeddingService
from estatehub_ai.rag.vector_store import VectorStore


# Load documents
documents = load_all_documents("data/documents")

# Split documents into chunks
chunks = split_documents(documents)

# Generate embeddings
embedding_service = EmbeddingService()

texts = [chunk.page_content for chunk in chunks]

embeddings = embedding_service.embed_documents(texts)

# Store everything in ChromaDB
vector_store = VectorStore()

total = vector_store.add_documents(chunks, embeddings)

print(f"Successfully stored {total} chunks in ChromaDB")
