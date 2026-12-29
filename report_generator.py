
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf_report(score, matching, missing, suggestions):

    # Create PDF in memory
    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    # Report title
    content.append(
        Paragraph("AI Resume Analyzer Report", styles["Title"])
    )

    content.append(Spacer(1, 20))

    # Match score
    content.append(
        Paragraph(f"Resume Match Score: {score}%", styles["Heading2"])
    )

    content.append(Spacer(1, 15))

    # Matching skills
    content.append(
        Paragraph("Matching Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(", ".join(matching) if matching else "None", styles["Normal"])
    )

    content.append(Spacer(1, 15))

    # Missing skills
    content.append(
        Paragraph("Missing Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(", ".join(missing) if missing else "None", styles["Normal"])
    )

    content.append(Spacer(1, 15))

    # Improvement suggestions
    content.append(
        Paragraph("Improvement Suggestions", styles["Heading2"])
    )

    for suggestion in suggestions:
        content.append(
            Paragraph("- " + suggestion, styles["Normal"])
        )
        content.append(Spacer(1, 5))

    # Build PDF
    pdf.build(content)

    buffer.seek(0)

    return buffer.getvalue()
