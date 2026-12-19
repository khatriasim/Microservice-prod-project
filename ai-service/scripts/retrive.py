
from estatehub_ai.rag.retriever import Retriever

retriever = Retriever()

query = "How can users search for properties?"

results = retriever.retrieve(query)

print("Retrieved results:")

for document in results["documents"][0]:
    print("\n", document)
