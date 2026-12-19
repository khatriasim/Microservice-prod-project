
from estatehub_ai.rag.document_loader import load_all_documents
from estatehub_ai.rag.text_splitter import split_documents

documents = load_all_documents("data/documents")

chunks = split_documents(documents)

print("Total documents:", len(documents))
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk.page_content)
    print("Metadata:", chunk.metadata)
