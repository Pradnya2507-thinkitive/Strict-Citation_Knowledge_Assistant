
from src.embeddings.embedding_service import EmbeddingService
from src.indexing.vector_store import VectorStore


def main():
    embedding_service = EmbeddingService()
    vector_store = VectorStore()

    # query = "What are the core functions of the NIST AI Risk Management Framework?"

    # print("\nQuestion:", query)
    query = input("\nEnter your question: ")

    print("\nQuestion:", query)

    query_embedding = embedding_service.generate_embedding(query)

    results = vector_store.search(
        query_embedding=query_embedding,
        top_k=5
    )

    print("\nRelevant document chunks:\n")

    for index, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][index]
        distance = results["distances"][0][index]

        print(f"Result {index + 1}")
        print("Source:", metadata["source"])
        print("Page:", metadata["page_number"])
        print("Distance:", round(distance, 4))
        print("Text:", document[:400])
        print("-" * 60)


if __name__ == "__main__":
    main()
