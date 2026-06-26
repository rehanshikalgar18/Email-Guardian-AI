from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(prediction, risk_score, urls, matches, url_risks):

    filename = "Email_Security_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("Email Guardian AI", styles["Title"])
    )

    story.append(
        Paragraph("<br/>", styles["Normal"])
    )

    result = "Suspicious Email" if prediction == 1 else "Safe Email"

    story.append(
        Paragraph(f"<b>Scan Result:</b> {result}", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>Risk Score:</b> {risk_score}%", styles["Normal"])
    )

    story.append(
        Paragraph(f"<b>URLs Found:</b> {len(urls)}", styles["Normal"])
    )

    if matches:
        story.append(
            Paragraph(
                "<b>Phishing Keywords:</b> " + ", ".join(matches),
                styles["Normal"]
            )
        )
    else:
        story.append(
            Paragraph(
                "<b>Phishing Keywords:</b> None",
                styles["Normal"]
            )
        )

    story.append(
        Paragraph("<br/><b>Suspicious URL Indicators</b>", styles["Heading2"])
    )

    if url_risks:

        for risk in url_risks:

            story.append(
                Paragraph("• " + risk, styles["Normal"])
            )

    else:

        story.append(
            Paragraph("No suspicious URLs detected.", styles["Normal"])
        )

    story.append(
        Paragraph("<br/><b>Recommendation</b>", styles["Heading2"])
    )

    if prediction == 1:

        story.append(
            Paragraph(
                "Avoid clicking links or sharing personal information. Delete this email if you do not trust the sender.",
                styles["Normal"]
            )
        )

    else:

        story.append(
            Paragraph(
                "No major threats detected. Stay cautious with unknown senders.",
                styles["Normal"]
            )
        )

    doc.build(story)

    return filename