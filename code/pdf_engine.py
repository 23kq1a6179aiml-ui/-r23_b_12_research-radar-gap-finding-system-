import fitz
import hashlib
import re
from difflib import SequenceMatcher
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PATTERNS = [
    ("Dataset limitation", r"\b(limited dataset|small dataset|limited number of samples|small sample size|data scarcity|lack of data)\b"),
    ("Method limitation", r"\b(limitation(s)? of (the )?(proposed )?(method|approach|model)|methodological limitation|computationally expensive)\b"),
    ("Future research", r"\b(future work|future research|further research|future studies|remain(s)? to be explored)\b"),
    ("Unresolved challenge", r"\b(remains? a challenge|still challenging|not yet resolved|open problem|unresolved issue)\b"),
    ("Scope limitation", r"\b(not considered|outside the scope|not addressed|not investigated|restricted to)\b"),
    ("Performance limitation", r"\b(limited performance|low accuracy|poor generalization|overfitting|high error rate)\b"),
]

def sentence_split(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", re.sub(r"\s+", " ", text))

def recommendation(category):
    mapping = {
        "Dataset limitation": "Evaluate the approach on a larger, more diverse and independently collected dataset.",
        "Method limitation": "Compare an alternative method or hybrid approach and document its computational trade-offs.",
        "Future research": "Translate the authors' stated future-work direction into a measurable research question.",
        "Unresolved challenge": "Define a focused experiment that isolates the unresolved challenge and evaluates it with suitable metrics.",
        "Scope limitation": "Extend the study to an excluded setting, population, condition or application domain.",
        "Performance limitation": "Test model improvements with suitable baselines, validation strategy and error analysis."
    }
    return mapping.get(category, "Review the original paper and formulate a testable follow-up research question.")

def analyse_pdf(data, filename):
    doc = fitz.open(stream=data, filetype="pdf")
    page_text = [p.get_text("text") for p in doc]
    text = "\n".join(page_text)
    warnings = []
    if len(text.strip()) < 150:
        warnings.append("Very little selectable text was extracted. This may be a scanned PDF; OCR is not included.")
    if len(text.split()) < 250:
        warnings.append("Short extracted text may reduce the reliability of analysis.")
    candidates, seen = [], set()
    for sentence in sentence_split(text):
        s = sentence.strip()
        if len(s) < 45 or len(s) > 650:
            continue
        for category, pattern in PATTERNS:
            if re.search(pattern, s, flags=re.I):
                key = re.sub(r"\W+", "", s.lower())
                if key not in seen:
                    seen.add(key)
                    candidates.append({
                        "category": category,
                        "evidence": s,
                        "confidence": min(0.92, 0.55 + min(len(s),300)/1000),
                        "recommendation": recommendation(category)
                    })
                break
    return {
        "filename": filename,
        "file_hash": hashlib.sha256(data).hexdigest(),
        "page_count": len(doc),
        "word_count": len(text.split()),
        "text": text,
        "gaps": candidates[:50],
        "gap_count": min(len(candidates),50),
        "warnings": warnings,
        "topic": ""
    }

def compare_documents(records):
    texts = [r.get("text","")[:100000] for r in records]
    try:
        matrix = TfidfVectorizer(stop_words="english", max_features=12000).fit_transform(texts)
        scores = cosine_similarity(matrix)
    except ValueError:
        scores = [[0.0 for _ in texts] for _ in texts]
    names = [r["filename"] for r in records]
    rows = []
    for i, name in enumerate(names):
        row = {"Paper": name}
        for j, other in enumerate(names):
            row[other] = "—" if i == j else f"{scores[i][j]:.3f}"
        rows.append(row)
    return __import__("pandas").DataFrame(rows)

def find_duplicates(files):
    findings, hashes = {}, {}
    for name, data in files:
        digest = hashlib.sha256(data).hexdigest()
        if digest in hashes:
            findings[name] = f"Exact duplicate: {name} matches {hashes[digest]} (same SHA-256 file hash)."
        else:
            hashes[digest] = name
    for i in range(len(files)):
        for j in range(i+1, len(files)):
            a = re.sub(r"[^a-z0-9]+"," ",files[i][0].lower()).strip()
            b = re.sub(r"[^a-z0-9]+"," ",files[j][0].lower()).strip()
            ratio = SequenceMatcher(None,a,b).ratio()
            if ratio >= 0.88 and files[i][0] != files[j][0]:
                findings[files[j][0]] = f"Possible similar-title match ({ratio:.0%}): {files[i][0]} ↔ {files[j][0]}. Verify manually."
    return list(findings.values())
