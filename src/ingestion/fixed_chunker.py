
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


def fixed_size_chunk(document: dict) -> list[dict]:
    text = document["text"].strip()

    if not text:
        return []

    chunks = []
    start = 0
    chunk_number = 1

    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))

        if end < len(text):
            boundary = text.rfind(" ", start, end)
            if boundary > start:
                end = boundary

        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append({
                "chunk_id": (
                    f'{document["source"]}_'
                    f'{document["page_number"]}_fixed_{chunk_number}'
                ),
                "source": document["source"],
                "page_number": document["page_number"],
                "chunk_number": chunk_number,
                "chunking_strategy": "fixed_size",
                "text": chunk_text
            })

            chunk_number += 1

        if end >= len(text):
            break

        start = end - CHUNK_OVERLAP

    return chunks
