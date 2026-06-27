from rag.retriever import get_retriever

retriever = get_retriever()

query = "What are the pricing plans?"

results = retriever.invoke(query)

print("Retrieved Documents:\n")

for i, doc in enumerate(results, start=1):
    print("=" * 60)
    print(f"Result {i}")
    print("=" * 60)
    print(doc.page_content)
    print()
    