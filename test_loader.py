from rag.load_documents import load_company_documents

docs = load_company_documents()

print(f"Total document chunks: {len(docs)}")

print("\n")

for i, doc in enumerate(docs, start=1):
    print("=" * 60)
    print(f"Document {i}")
    print("=" * 60)
    print(doc.page_content)
    print("\n")
    