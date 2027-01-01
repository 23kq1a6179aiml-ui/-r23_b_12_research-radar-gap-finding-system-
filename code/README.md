# Research Radar – 4th Year AIML Project

## Modules
- Crossref scholarly paper search with publication-year filtering
- Multiple PDF text extraction using PyMuPDF
- Candidate research-gap evidence mining with transparent NLP phrase patterns
- TF-IDF cosine similarity for paper comparison
- Exact duplicate detection using SHA-256 and similar-filename warnings
- SQLite analysis history
- Downloadable PDF analysis reports

## Setup (Windows / Python 3.12)
```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Or double-click `run_windows.bat`.

## Academic honesty / limitations
This is an NLP-assisted research screening prototype, not a validated autonomous scientific discovery model. Gap candidates are extracted using transparent phrase patterns. TF-IDF cosine similarity is lexical similarity, not deep semantic understanding. Scanned PDFs may require OCR. Human review is required before claiming a research gap. Evaluate the system on a manually labelled set before reporting accuracy.
