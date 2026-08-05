from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
        filename,
        organization,
        assessor,
        department,
        date,
        framework,
        score,
        risk,
        completed,
        missing,
        recommendations
):

    doc = SimpleDocTemplate(filename, pagesize=letter)

    styles = getSampleStyleSheet()

    content = []

    # Title
    content.append(
        Paragraph(
            "CyberComply Compliance Assessment Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))


    # Assessment Details
    content.append(
        Paragraph(
            "Assessment Details",
            styles["Heading2"]
        )
    )

    details = f"""
    Organization: {organization}<br/>
    Assessor: {assessor}<br/>
    Department: {department}<br/>
    Date: {date}<br/>
    Framework: {framework}<br/>
    """

    content.append(
        Paragraph(details, styles["Normal"])
    )

    content.append(Spacer(1, 20))


    # Score
    content.append(
        Paragraph(
            "Compliance Summary",
            styles["Heading2"]
        )
    )

    summary = f"""
    Compliance Score: {score}%<br/>
    Risk Level: {risk}
    """

    content.append(
        Paragraph(summary, styles["Normal"])
    )

    content.append(Spacer(1, 20))


    # Completed Controls
    content.append(
        Paragraph(
            "Completed Controls",
            styles["Heading2"]
        )
    )

    for item in completed:

        content.append(
            Paragraph(
                "✓ " + item,
                styles["Normal"]
            )
        )


    content.append(Spacer(1, 20))


    # Missing Controls
    content.append(
        Paragraph(
            "Missing Controls",
            styles["Heading2"]
        )
    )

    for item in missing:

        content.append(
            Paragraph(
                "✗ " + item,
                styles["Normal"]
            )
        )


    content.append(Spacer(1, 20))


    # Recommendations
    content.append(
        Paragraph(
            "Recommendations",
            styles["Heading2"]
        )
    )

    for item in recommendations:

        content.append(
            Paragraph(
                "• " + item,
                styles["Normal"]
            )
        )


    doc.build(content)