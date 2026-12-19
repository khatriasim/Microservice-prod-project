import uuid
import chromadb
from langchain_core.documents import Document
from estatehub_ai.core.config import settings

class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_PERSIST_DIRECTORY
        )
        self.collection = self.client.get_or_create_collection(
            name="estatehub_documents",
            metadata={"hnsw:space": "cosine"}
        )


    def add_documents(
            self,
            documents: list[Document],
            embeddings: list[list[float]]
    ):
        ids = [str(uuid.uuid4()) for _ in documents]
        self.collection.add(
            ids=ids,
            documents=[doc.page_content for doc in documents],
            embeddings=embeddings,
            metadatas=[doc.metadata for doc in documents]
        )

        return len(ids)