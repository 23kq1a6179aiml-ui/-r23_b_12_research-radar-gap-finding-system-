import streamlit as st
import pandas as pd
from research_radar.search import search_crossref
from research_radar.pdf_engine import analyse_pdf, compare_documents, find_duplicates
from research_radar.storage import init_db, save_analysis, load_analyses
from research_radar.reporting import build_pdf_report

st.set_page_config(page_title="Research Radar", page_icon="🔬", layout="wide")
init_db()

st.markdown("""
<style>
.stApp {background:#f5f7fb;color:#172033}
.block-container {padding-top:1.7rem;max-width:1450px}
.hero {background:linear-gradient(115deg,#172554,#334e91);padding:28px 32px;border-radius:18px;color:white;margin-bottom:20px}
.hero h1 {color:white;font-size:2.3rem;margin:0}
.hero p {color:#dbeafe;margin:8px 0 0 0}
.metric {background:white;padding:17px;border:1px solid #e5eaf2;border-radius:14px}
div[data-testid="stMetric"] {background:white;border:1px solid #e5eaf2;padding:14px;border-radius:14px}
.panel {background:white;padding:18px;border:1px solid #e5eaf2;border-radius:14px}
.small-note {color:#64748b;font-size:0.9rem}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🔬 RESEARCH RADAR</h1><p>AI-assisted Research Gap Discovery and Literature Analysis Platform</p></div>', unsafe_allow_html=True)

records = load_analyses()
total_gaps = sum(x["gap_count"] for x in records)
c1,c2,c3,c4 = st.columns(4)
c1.metric("Analysed papers", len(records))
c2.metric("Candidate gaps", total_gaps)
c3.metric("Research topics", len(set(x["topic"] for x in records if x["topic"])))
c4.metric("Stored reports", len(records))

page = st.sidebar.radio("PROJECT MODULES", [
    "Overview", "Research Paper Search", "Multi-PDF Gap Analysis",
    "Paper Similarity & Comparison", "Duplicate Detection", "Reports & History", "Methodology"
])

if page == "Overview":
    st.subheader("Project Overview")
    a,b = st.columns([1.3,1])
    with a:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### Research intelligence workflow")
        st.write("1. Discover scholarly publications by topic and publication year.")
        st.write("2. Upload multiple research papers and extract their text and sections.")
        st.write("3. Identify evidence sentences that may indicate limitations or future work.")
        st.write("4. Compare papers using TF-IDF cosine similarity and shared themes.")
        st.write("5. Review recommendations and export an analysis report.")
        st.markdown('</div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown("### Technology stack")
        st.write("Python • Streamlit • Crossref API • PyMuPDF • difflib • haslib")
        st.caption("The system provides decision support. Researchers must validate each candidate gap against the source paper.")
        st.markdown('</div>', unsafe_allow_html=True)
    st.subheader("Recent analysis")
    if records:
        st.dataframe(pd.DataFrame(records)[["filename","topic","gap_count","created_at"]], use_container_width=True, hide_index=True)
    else:
        st.info("No papers analysed yet. Open Multi-PDF Gap Analysis to begin.")

elif page == "Research Paper Search":
    st.subheader("Research Paper Discovery")
    q = st.text_input("Research topic", placeholder="e.g., deep learning for crop disease detection")
    col1,col2 = st.columns(2)
    with col1: year_from = st.number_input("From year", min_value=1900, max_value=2100, value=2019)
    with col2: year_to = st.number_input("To year", min_value=1900, max_value=2100, value=2026)
    count = st.slider("Maximum results", 5, 30, 15)
    if st.button("Search scholarly papers", type="primary"):
        if not q.strip(): st.warning("Enter a topic first.")
        elif year_from > year_to: st.warning("From year must not be greater than To year.")
        else:
            with st.spinner("Contacting Crossref..."):
                results, error = search_crossref(q.strip(), count, int(year_from), int(year_to))
            if error: st.warning(error)
            st.session_state["search_results"] = results
    results = st.session_state.get("search_results", [])
    st.caption(f"{len(results)} result(s)")
    for p in results:
        with st.expander(p["title"]):
            st.write("**Authors:** " + (p["authors"] or "Not available"))
            st.write("**Publication:** " + (p["journal"] or "Not available"))
            st.write("**Year:** " + (str(p["year"]) if p["year"] else "Not available"))
            st.write("**DOI:** " + (p["doi"] or "Not available"))
            if p["url"]: st.markdown(f"[Open paper / publisher page]({p['url']})")

elif page == "Multi-PDF Gap Analysis":
    st.subheader("Multi-Paper Research Gap Analysis")
    topic = st.text_input("Research topic / project domain", key="analysis_topic")
    uploads = st.file_uploader("Upload research paper PDFs", type=["pdf"], accept_multiple_files=True)
    if uploads:
        st.caption(f"{len(uploads)} PDF(s) selected")
    if st.button("Analyse uploaded papers", type="primary"):
        if not uploads: st.warning("Upload at least one PDF.")
        else:
            progress = st.progress(0)
            done = []
            for i, f in enumerate(uploads):
                try:
                    result = analyse_pdf(f.getvalue(), f.name)
                    result["topic"] = topic.strip()
                    save_analysis(result)
                    done.append(result)
                except Exception as e:
                    st.error(f"{f.name}: {e}")
                progress.progress((i+1)/len(uploads))
            st.success(f"Analysis finished for {len(done)} paper(s).")
            st.session_state["latest_analysis"] = done
    for item in st.session_state.get("latest_analysis", []):
        with st.expander(f"📄 {item['filename']} — {len(item['gaps'])} candidate gap(s)", expanded=True):
            st.write(f"**Pages extracted:** {item['page_count']} | **Words:** {item['word_count']}")
            if item["warnings"]:
                for w in item["warnings"]: st.warning(w)
            if item["gaps"]:
                for n,g in enumerate(item["gaps"],1):
                    st.markdown(f"**{n}. {g['category']}** · confidence {g['confidence']:.0%}")
                    st.write(g["evidence"])
                    st.write("**Possible research direction:** " + g["recommendation"])
                    st.divider()
            else:
                st.info("No limitation/future-work evidence phrases were detected. This does not prove that no research gap exists.")
            st.caption("Candidate evidence is generated using transparent NLP/text rules and requires human verification.")

elif page == "Paper Similarity & Comparison":
    st.subheader("Paper Similarity & Comparison")
    records = load_analyses()
    if len(records) < 2:
        st.info("Analyse at least two papers first.")
    else:
        names = [f"{r['filename']} (ID {r['id']})" for r in records]
        selected = st.multiselect("Choose papers", names, default=names[:min(4,len(names))])
        chosen = [records[names.index(x)] for x in selected]
        if len(chosen) >= 2:
            matrix = compare_documents(chosen)
            st.dataframe(matrix, use_container_width=True)
            st.caption("TF-IDF cosine similarity measures text similarity; it is not proof that two papers make the same contribution.")

elif page == "Duplicate Detection":
    st.subheader("Duplicate Paper Detection")
    files_in = st.file_uploader("Select PDFs to check", type=["pdf"], accept_multiple_files=True, key="dup_upload")
    if st.button("Check duplicates", type="primary"):
        if not files_in: st.warning("Select two or more PDFs.")
        else:
            result = find_duplicates([(f.name, f.getvalue()) for f in files_in])
            st.metric("Files checked", len(files_in))
            if result:
                for item in result:
                    st.warning(item)
            else: st.success("No exact or high-similarity title duplicates detected in this selection.")

elif page == "Reports & History":
    st.subheader("Analysis History & Export")
    records = load_analyses()
    if not records: st.info("No saved analyses yet.")
    else:
        st.dataframe(pd.DataFrame(records)[["id","filename","topic","gap_count","created_at"]], use_container_width=True, hide_index=True)
        ids = {f"{r['filename']} | {r['created_at']} | ID {r['id']}": r for r in records}
        label = st.selectbox("Select report", list(ids))
        chosen = ids[label]
        report_bytes = build_pdf_report(chosen)
        st.download_button("Download selected analysis as PDF", report_bytes, file_name=f"ResearchRadar_{chosen['id']}.pdf", mime="application/pdf", type="primary")

elif page == "Methodology":
    st.subheader("Methodology and Technical Details")
    st.markdown("""
    **1. Scholarly discovery:** Crossref REST API returns bibliographic metadata for a topic and year range.

    **2. PDF processing:** PyMuPDF extracts text from selectable-text PDF documents and attempts to identify common sections.

    **3. Candidate gap mining:** phrase patterns identify sentences associated with limitations, future work, constraints and unresolved challenges. Evidence sentences are retained for inspection.

    **4. Similarity analysis:** TF-IDF vectorization and cosine similarity estimate lexical/content similarity between uploaded papers.

    **5. Duplicate detection:** SHA-256 detects byte-identical files. Normalized filenames are additionally compared as a warning signal.

    **6. Recommendation layer:** transparent category-based rules map evidence themes to possible follow-up research directions.

    **Limitations:** scanned PDFs may require OCR; implicit gaps may be missed; phrase matches can be false positives; recommendations are suggestions, not validated scientific conclusions. A human researcher must inspect the original paper.
    """)
    st.info("For an academic demonstration, report evaluation results from a manually reviewed test set. Do not claim model accuracy unless you have measured it.")
