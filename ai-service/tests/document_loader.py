from estatehub_ai.rag.document_loader import load_all_documents


documents = load_all_documents("data/documents")

print("\nTotal documents loaded:", len(documents))

for document in documents:
    print("\nContent:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)