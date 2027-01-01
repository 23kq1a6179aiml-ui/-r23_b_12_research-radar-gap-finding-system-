from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

def build_pdf_report(item):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=42, leftMargin=42, topMargin=42, bottomMargin=42)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("Research Radar – Research Gap Analysis Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"<b>Paper:</b> {item['filename']}", styles["BodyText"]),
        Paragraph(f"<b>Topic:</b> {item.get('topic','') or 'Not specified'}", styles["BodyText"]),
        Paragraph(f"<b>Pages:</b> {item['page_count']} &nbsp;&nbsp; <b>Words:</b> {item['word_count']}", styles["BodyText"]),
        Spacer(1, 14),
        Paragraph("Candidate Research Gaps and Evidence", styles["Heading2"])
    ]
    if not item["gaps"]:
        story.append(Paragraph("No matching evidence phrases were detected.", styles["BodyText"]))
    for i,g in enumerate(item["gaps"],1):
        story += [
            Paragraph(f"{i}. {g['category']} (heuristic score: {g['confidence']:.0%})", styles["Heading3"]),
            Paragraph(g["evidence"].replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"), styles["BodyText"]),
            Paragraph("<b>Possible direction:</b> " + g["recommendation"], styles["BodyText"]),
            Spacer(1,8)
        ]
    story += [Spacer(1,10), Paragraph("Note: These are automatically identified candidate statements, not confirmed research gaps. Validate each item using the original paper and domain expertise.", styles["Italic"])]
    doc.build(story)
    return buffer.getvalue()
