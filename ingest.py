
from src.ingestion.document_loader import load_all_documents
from src.ingestion.fixed_chunker import fixed_size_chunk
from src.ingestion.semantic_chunker import semantic_chunk
from src.embeddings.embedding_service import EmbeddingService
from src.indexing.vector_store import VectorStore


# Choose the chunking strategy
CHUNKING_STRATEGY = "semantic"
# CHUNKING_STRATEGY = "fixed"


def main():
    print("\n1. Loading documents...")

    documents = load_all_documents("data/raw")

    print(f"Loaded {len(documents)} pages/documents.")

    print("\n2. Creating chunks...")

    all_chunks = []

    for document in documents:
        if CHUNKING_STRATEGY == "fixed":
            chunks = fixed_size_chunk(document)

        elif CHUNKING_STRATEGY == "semantic":
            chunks = semantic_chunk(document)

        else:
            raise ValueError("Invalid chunking strategy.")

        all_chunks.extend(chunks)

    print(f"Created {len(all_chunks)} chunks.")

    if not all_chunks:
        print("No chunks generated. Check your input documents.")
        return

    print("\n3. Generating embeddings...")

    embedding_service = EmbeddingService()

    texts = [chunk["text"] for chunk in all_chunks]

    embeddings = embedding_service.generate_embeddings(texts)

    print(f"Generated {len(embeddings)} embeddings.")

    print("\n4. Storing in ChromaDB...")

    vector_store = VectorStore()

    vector_store.add_documents(all_chunks, embeddings)

    print("\n5. Ingestion completed.")

    print("Total records in ChromaDB:", vector_store.count())


if __name__ == "__main__":
    main()
