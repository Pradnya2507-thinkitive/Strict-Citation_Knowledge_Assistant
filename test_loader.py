from src.ingestion.document_loader import load_all_documents

documents = load_all_documents()

print(f"\nTotal extracted pages/documents: {len(documents)}")

for document in documents[:5]:
    print("\n------------------------------")
    print("Source:", document["source"])
    print("Page:", document["page_number"])
    print("Text preview:", document["text"][:300])