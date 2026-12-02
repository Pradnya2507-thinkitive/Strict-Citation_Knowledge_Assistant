
import pymupdf as fitz
from pathlib import Path


def extract_pdf_pages(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.

    Each page contains:
    - source: PDF filename
    - page_number: Original PDF page number (1-based)
    - text: Extracted page text
    """

    pdf_path = Path(file_path)
    extracted_pages = []

    with fitz.open(pdf_path) as pdf:
        for page_index, page in enumerate(pdf):
            text = page.get_text("text")

            extracted_pages.append({
                "source": pdf_path.name,
                "page_number": page_index + 1,
                "text": text.strip()
            })

    return extracted_pages
