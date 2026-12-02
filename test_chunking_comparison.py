
from src.ingestion.document_loader import load_all_documents
from src.ingestion.fixed_chunker import fixed_size_chunk
from src.ingestion.semantic_chunker import semantic_chunk


documents = load_all_documents()

fixed_chunks = []
semantic_chunks = []

for document in documents:
    fixed_chunks.extend(fixed_size_chunk(document))
    semantic_chunks.extend(semantic_chunk(document))

print("\n========== CHUNKING COMPARISON ==========")

print("Total documents/pages:", len(documents))
print("Fixed-size chunks:", len(fixed_chunks))
print("Semantic chunks:", len(semantic_chunks))

print("\n--- FIXED-SIZE EXAMPLE ---")
print(fixed_chunks[0]["text"][:300])

print("\n--- SEMANTIC EXAMPLE ---")
print(semantic_chunks[0]["text"][:300])
