# Research Radar: Research Gap Finding System

An AI-assisted research paper analysis and research gap identification platform that helps researchers search, analyze, compare and explore multiple research papers through a single web application.

Research Radar uses Python, Streamlit, Natural Language Processing (NLP), TF-IDF similarity and PDF text extraction techniques to identify potential research gaps and provide evidence-based future research directions.

## Project Overview

Research Radar provides a unified platform for simplifying the initial literature review process.

| Module | What it does |
|---|---|
| Dashboard | Displays analysis statistics and project metrics. |
| Research Paper Search | Searches research papers by topic and publication year using Crossref. |
| PDF Analysis | Extracts text and analyzes uploaded research papers. |
| Research Gap Detection | Identifies potential research gaps using text patterns. |
| Paper Comparison | Compares analyzed papers using TF-IDF and cosine similarity. |
| Analysis History | Stores and displays previous analysis records. |
| PDF Report Generation | Generates downloadable analysis reports. |

## Key Features

- Search research papers by topic and publication year.
- Upload and analyze multiple research paper PDFs.
- Extract meaningful text using PDF processing.
- Identify candidate research gaps from limitations and future-work statements.
- Categorize research gap evidence.
- Display evidence sentences for transparent verification.
- Compare research papers using similarity scores.
- Maintain analysis history using local storage.
- Generate PDF reports.
- Handle individual PDF processing errors without stopping the entire batch.

## How the System Works

```text
User Input
    |
    v
Research Topic / PDF Upload
    |
    v
Input Validation
    |
    v
Paper Search / PDF Text Extraction
    |
    v
Text Processing and Sentence Splitting
    |
    v
Research Gap Identification
    |
    v
Gap Categorization and Evidence Extraction
    |
    v
Paper Similarity Comparison
    |
    v
Analysis History and Storage
    |
    v
PDF Report Generation
    |
    v
Final Results
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| Natural Language Processing | Text analysis and processing |
| Scikit-learn | TF-IDF and cosine similarity |
| Pandas | Data handling and analysis |
| SQLite | Local data storage |
| Crossref API | Research paper metadata search |
| SHA-256 | File identification |

## Research Gap Identification

The system analyzes research paper text and identifies sentences containing limitation-related and future-work-related expressions.

The identified sentences are categorized into candidate research gaps, with confidence scores and suggested research directions.

Each suggested gap is associated with its original evidence sentence so that users can manually verify the finding against the source paper.

## Paper Comparison

Research Radar uses TF-IDF vectorization and cosine similarity to compare analyzed research papers.

The similarity results are displayed through a comparison matrix, helping users understand the textual similarity between different papers.

## Project Folder Structure

```text
Research_Radar/
│
├── research_radar/
│   ├── __init__.py
│   ├── pdf_engine.py
│   ├── reporting.py
│   ├── search.py
│   └── storage.py
│
├── app.py
├── requirements.txt
├── research_radar.db
├── run_windows.bat
├── .gitignore
└── README.md
```

## Installation and Execution

### Requirements

- Python 3.10 or later
- Visual Studio Code
- Internet connection for research paper search

### Step 1: Clone the Repository

```bash
git clone https://github.com/23kq1a6179aiml-ui/-r23_b_12_research-radar-gap-finding-system-.git
```

### Step 2: Navigate to the Project Folder

```bash
cd -r23_b_12_research-radar-gap-finding-system-/code
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser. If it does not open automatically, use the local URL displayed in the terminal.

## Live Demo

[Research Radar – Gap Finding System](https://research-radar-gap-finding-system.streamlit.app/)

## GitHub Repository

[View Research Radar Source Code](https://github.com/23kq1a6179aiml-ui/-r23_b_12_research-radar-gap-finding-system-)

## Limitations

- The current implementation primarily supports text-based PDF documents.
- Scanned PDFs may require OCR support, which is not implemented in this version.
- Research gap identification is based on text patterns and may not identify every implicit research gap.
- Identified gaps require manual verification by the researcher.
- Research paper search depends on Crossref API availability and internet connectivity.
- Similarity scores represent textual similarity and do not establish scientific equivalence.
- Duplicate detection and report export require additional validation.

## Future Enhancements

- Add OCR support for scanned research papers.
- Improve research gap detection using advanced NLP and transformer-based models.
- Add citation network analysis.
- Improve duplicate paper detection.
- Support DOCX, CSV and BibTeX exports.
- Add source-page references for extracted evidence.
- Build a manually verified dataset to evaluate precision, recall and F1-score.
- Improve research gap ranking and recommendation quality.

## Conclusion

Research Radar brings research paper search, PDF analysis, literature comparison, research gap identification and report generation together in one platform.

It aims to reduce the manual effort involved in the initial literature review process and help researchers explore potential research directions through evidence-linked findings.
