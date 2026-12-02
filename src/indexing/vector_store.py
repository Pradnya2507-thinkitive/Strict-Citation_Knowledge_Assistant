
import chromadb
from pathlib import Path


class VectorStore:
    def __init__(
        self,
        persist_directory: str = "vector_store/chroma_db",
        collection_name: str = "knowledge_documents"
    ):
        Path(persist_directory).mkdir(
            parents=True,
            exist_ok=True
        )

        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        chunks: list[dict],
        embeddings: list[list[float]]
    ):
        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match."
            )

        if not chunks:
            print("No chunks to store.")
            return

        ids = []
        texts = []
        metadatas = []

        for chunk in chunks:
            ids.append(chunk["chunk_id"])
            texts.append(chunk["text"])

            metadatas.append({
                "source": chunk["source"],
                "page_number": (
                    chunk["page_number"]
                    if chunk["page_number"] is not None
                    else -1
                ),
                "chunk_number": chunk["chunk_number"],
                "chunking_strategy": chunk["chunking_strategy"]
            })

        self.collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

        print(f"Successfully stored {len(chunks)} chunks.")

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5
    ) -> dict:
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

    def count(self) -> int:
        return self.collection.count()
