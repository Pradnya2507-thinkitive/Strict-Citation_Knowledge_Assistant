# Strict-Citation_Knowledge_Assistant
The Strict-Citation Knowledge Assistant is a document-grounded Question Answering application based on Retrieval-Augmented Generation (RAG). Its objective is to answer questions using only the supplied knowledge-base documents, provide verifiable source citations, and refuse when the retrieved evidence is missing or insufficient.

Test from scratch on Windows
Open a new PowerShell terminal and run:
# 1. Clone the project
git clone YOUR_GITHUB_REPOSITORY_URL
cd strict-citation-rag
# 2. Create virtual environment
python -m venv venv
# 3. Activate environment
.\venv\Scripts\Activate.ps1
# 4. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
# 5. Configure environment
Copy-Item .env.example .env
# 6. Place the required PDFs inside data/raw/
# 7. Run document ingestion
python ingest.py
# 8. Run evaluation
python eval.py
# 9. Start application
streamlit run app.py



