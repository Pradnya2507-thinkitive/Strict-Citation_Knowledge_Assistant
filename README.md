# Strict-Citation_Knowledge_Assistant
# Summary
The Strict-Citation Knowledge Assistant is a document-grounded Question Answering application based on Retrieval-Augmented Generation (RAG). Its objective is to answer questions using only the supplied knowledge-base documents, provide verifiable source citations, and refuse when the retrieved evidence is missing or insufficient.


Project Architecture:
<img width="1910" height="2308" alt="mermaid-diagram" src="https://github.com/user-attachments/assets/f8af4233-6fdc-4419-8709-015b9b178dac" />

Folder Structure : 
strict-citation-rag/
│
├── data/
├── indexes/
│
├── src/
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embedding_service.py
│   │
│   ├── evaluation/
│   ├── generation/
│   ├── guardrails/
│   │
│   ├── indexing/
│   │   ├── __init__.py
│   │   └── vector_store.py
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── fixed_chunker.py
│   │   ├── pdf_parser.py
│   │   ├── semantic_chunker.py
│   │   └── text_cleaner.py
│   │
│   ├── retrieval/
│   └── config.py
│
├── tests/
├── vector_store/
│   └── chroma_db/
│
├── venv/
├── .env.example
├── .gitignore
├── app.py
├── eval.py
├── ingest.py
├── README.md
├── requirements.txt
├── test_chunking_comparison.py
├── test_loader.py
└── test_search.py

Test from scratch on Windows
Open a new PowerShell terminal and run:
1. Clone the project
git clone YOUR_GITHUB_REPOSITORY_URL
cd strict-citation-rag
2. Create virtual environment
python -m venv venv
3. Activate environment
.\venv\Scripts\Activate.ps1
4. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
5. Configure environment
Copy-Item .env.example .env
6. Place the required PDFs inside data/raw/
7. Run document ingestion
python ingest.py
8. Run evaluation
python eval.py
9. Start application
streamlit run app.py


Design Decisions
1. Chunking Strategy : 
I implemented two chunking strategies: fixed-size and semantic chunking. Fixed-size chunking uses 1,000 characters per chunk with a 150-character overlap to preserve context between consecutive chunks. Semantic chunking splits documents into sentences and compares adjacent sentence embeddings using cosine similarity. A similarity threshold of 0.55 determines when a new chunk should begin, with a maximum chunk size of 1,500 characters. This allows related sentences to remain together while separating less-related content. Both strategies preserve source filename and page number metadata for accurate citations.
2. Embedding Model : 
I selected sentence-transformers/all-MiniLM-L6-v2 because it is lightweight, efficient, and suitable for semantic search. It generates 384-dimensional embeddings and supports local execution, avoiding dependency on a paid embedding API. The same model is used for document chunks and user queries to maintain consistency. Embeddings are normalized before storage in ChromaDB, which uses cosine distance for similarity-based retrieval.
3. Hallucination Prevention : 
The application is designed to follow a strict retrieval-based answering approach. The LLM will generate answers only from retrieved document context, rather than relying on its general knowledge. The planned AI Guardrails include relevance checking, evidence validation, and strict refusal when the retrieved documents do not contain sufficient information. A citation validator will verify that factual claims reference the correct source filename and page number. Unanswerable questions will be tested through automated evaluation to measure refusal accuracy.
Note: Retrieval and metadata preservation are implemented; the complete guardrails, LLM-based generation, and citation validation are planned for the next implementation phase.


<img width="609" height="209" alt="image" src="https://github.com/user-attachments/assets/cf6aa7da-5cb0-4689-924e-6eda46bf2ffe" />

Current Workflow : 
1. Load supported files from data/raw/ (PDF, Markdown and TXT).
2. Extract PDF text page by page using PyMuPDF; preserve filename and page number.
3. Inspect PDF pages for extracted text, embedded images and candidate tables.
4. Clean extracted text by normalizing whitespace and excessive blank lines.
5. Choose fixed-size or semantic chunking and preserve chunk metadata.
6. Generate embeddings using all-MiniLM-L6-v2.
7. Store chunk text, embeddings and metadata in a persistent ChromaDB collection.
8. Run a query embedding and use ChromaDB similarity search to retrieve candidate chunks.

<img width="738" height="323" alt="image (1)" src="https://github.com/user-attachments/assets/091547d9-6d08-4fa3-9052-7b4998cb9237" />
















