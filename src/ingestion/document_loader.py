
from pathlib import Path
from .pdf_parser import extract_pdf_pages


SUPPORTED_EXTENSIONS = {".pdf", ".md", ".txt"}


def load_document(file_path: Path) -> list[dict]:
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf_pages(str(file_path))

    if extension in {".md", ".txt"}:
        text = file_path.read_text(encoding="utf-8")

        return [{
            "source": file_path.name,
            "page_number": None,
            "text": text.strip()
        }]

    return []


def load_all_documents(data_directory: str = "data/raw") -> list[dict]:
    data_path = Path(data_directory)
    documents = []

    for file_path in data_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
            documents.extend(load_document(file_path))

    return documents
