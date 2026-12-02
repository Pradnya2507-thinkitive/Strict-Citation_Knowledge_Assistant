
import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)

SIMILARITY_THRESHOLD = 0.55
MAX_CHUNK_CHARACTERS = 1500


def split_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def semantic_chunk(document: dict) -> list[dict]:
    text = document["text"].strip()

    if not text:
        return []

    sentences = split_sentences(text)

    if not sentences:
        return []

    embeddings = model.encode(
        sentences,
        normalize_embeddings=True
    )

    chunks = []
    current_sentences = [sentences[0]]
    chunk_number = 1

    for index in range(1, len(sentences)):
        previous_embedding = embeddings[index - 1]
        current_embedding = embeddings[index]

        similarity = cosine_similarity(
            [previous_embedding],
            [current_embedding]
        )[0][0]

        current_text = " ".join(current_sentences)

        should_split = (
            similarity < SIMILARITY_THRESHOLD
            or len(current_text) + len(sentences[index])
            > MAX_CHUNK_CHARACTERS
        )

        if should_split:
            chunks.append({
                "chunk_id": (
                    f'{document["source"]}_'
                    f'{document["page_number"]}_semantic_{chunk_number}'
                ),
                "source": document["source"],
                "page_number": document["page_number"],
                "chunk_number": chunk_number,
                "chunking_strategy": "semantic",
                "text": current_text
            })

            chunk_number += 1
            current_sentences = [sentences[index]]

        else:
            current_sentences.append(sentences[index])

    # Save the final group
    if current_sentences:
        chunks.append({
            "chunk_id": (
                f'{document["source"]}_'
                f'{document["page_number"]}_semantic_{chunk_number}'
            ),
            "source": document["source"],
            "page_number": document["page_number"],
            "chunk_number": chunk_number,
            "chunking_strategy": "semantic",
            "text": " ".join(current_sentences)
        })

    return chunks
