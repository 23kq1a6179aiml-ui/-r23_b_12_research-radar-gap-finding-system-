# Research Radar – AI-Assisted Research Gap Discovery and Literature Analysis Platform

## 1. Project Overview

Research Radar is an AI-assisted research gap discovery and literature analysis platform developed using Python. The platform helps researchers discover scholarly papers, analyse research documents, identify potential research gaps, compare research papers and generate analysis reports.

It provides an interactive web interface to support academic research and literature analysis.

## 2. Objectives

- Discover scholarly research papers based on research topics.
- Analyse multiple research papers in PDF format.
- Identify potential research gaps from research literature.
- Compare research papers using text similarity techniques.
- Detect duplicate research papers.
- Generate downloadable PDF analysis reports.
- Maintain research analysis history.

## 3. Modules

### 3.1 Overview
Displays project information, analysed papers, candidate research gaps, research topics and recent analysis history.

### 3.2 Research Paper Search
Searches scholarly publications using research topics and publication year ranges through the Crossref API.

### 3.3 Multi-PDF Gap Analysis
Allows users to upload multiple research papers in PDF format, extract document text and identify potential limitations and future research directions.

### 3.4 Paper Similarity and Comparison
Compares research papers using TF-IDF and cosine similarity techniques.

### 3.5 Duplicate Detection
Identifies exact duplicate files using SHA-256 hashing and potential duplicate titles using filename similarity.

### 3.6 Reports and History
Maintains previously analysed research papers and generates downloadable PDF analysis reports.

### 3.7 Methodology
Explains the research paper discovery, PDF processing, candidate gap identification, similarity analysis and recommendation techniques.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Crossref REST API
- PyMuPDF
- TF-IDF
- Cosine Similarity
- SHA-256 Hashing
- SQLite Database

## 5. Repository Structure

```text
Research-Radar/
│
├── literature_review/
│   └── README.md
│
├── code/
│   ├── research radar gap finding system.py
│   └── research_radar/
│
├── report/
│   └── README.md
│
├── ppt/
│   └── README.md
│
├── dataset_links/
│   └── README.md
│
├── requirements.txt
│
└── README.md
```

## 6. Installation and Setup

1. Install Python on your system.
2. Clone the GitHub repository.
3. Open the project directory.
4. Install the required dependencies.

```bash
pip install -r requirements.txt
```

## 7. How to Run

Start the Streamlit application using:

```bash
streamlit run "research radar gap finding system.py"
```

Ensure that the required `research_radar` supporting modules are available in the project directory.

## 8. Expected Results

- Scholarly research paper search results.
- Research paper information and extracted text.
- Potential research gap identification.
- Research paper similarity comparison.
- Duplicate paper detection.
- Downloadable PDF analysis reports.
- Research analysis history.

## 9. Limitations

- Scanned PDF documents may require OCR.
- Some research gaps may not be identified automatically.
- Candidate research gaps require human verification.
- Similarity scores do not establish identical research contributions.
- Recommendations should be validated by researchers.

## 10. Conclusion

Research Radar provides an interactive platform for scholarly paper discovery, literature analysis, potential research gap identification, paper comparison and report generation. It supports researchers in understanding existing research and exploring possible future research directions.

## 11. Team Members
1. P.Vineela
2. M.Madhurima
3. A.Anusha
4. G.John mark
5. N. Vijay Kumar

## 12. Project Repository

GitHub Repository: https://github.com/23kq1a6179aiml-ui/-r23_b_12_research-radar-gap-finding-system-
