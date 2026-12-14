from io import BytesIO
from datetime import date
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(business_name, employee_count, industry, results):

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("SecureBiz", styles["Title"]))
    elements.append(Paragraph(
        "Cybersecurity Assessment Report", styles["Heading2"]
    ))

    elements.append(Spacer(1, 15))

    elements.append(Paragraph(
        f"Business: {escape(business_name)}", styles["Normal"]
    ))
    elements.append(Paragraph(
        f"Employees: {employee_count}", styles["Normal"]
    ))
    elements.append(Paragraph(
        f"Industry: {escape(industry)}", styles["Normal"]
    ))
    elements.append(Paragraph(
        f"Date: {date.today()}", styles["Normal"]
    ))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph(
        "Assessment Results", styles["Heading1"]
    ))

    elements.append(Paragraph(
        f"Security Score: {results['percentage']:.2f}%",
        styles["Normal"]
    ))

    elements.append(Paragraph(
        results["classification"], styles["Normal"]
    ))

    elements.append(Paragraph(
        "NIST Function Breakdown", styles["Heading1"]
    ))

    for function in results["function_scores"]:
        earned = results["function_scores"][function]
        maximum = results["function_max"][function]

        percentage = (earned / maximum) * 100 if maximum > 0 else 0

        elements.append(Paragraph(
            f"{function}: {percentage:.2f}%",
            styles["Normal"]
        ))

    elements.append(Paragraph(
        "Recommended Security Action Plan", styles["Heading1"]
    ))

    for practice in results["failed_practices"]:

        elements.append(Paragraph(
            practice["name"], styles["Heading2"]
        ))

        elements.append(Paragraph(
            f"Priority: {practice['priority']}", styles["Normal"]
        ))

        elements.append(Paragraph(
            f"NIST Subcategory: {practice['nist_id']}",
            styles["Normal"]
        ))

        elements.append(Paragraph(
            practice["recommendation"], styles["Normal"]
        ))

        elements.append(Spacer(1, 10))

    if not results["failed_practices"]:
        elements.append(Paragraph(
            "All assessed security practices are implemented.",
            styles["Normal"]
        ))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph(
        "This report is a self-assessment using a custom scoring "
        "system. It is not an official NIST certification or "
        "a comprehensive security audit.",
        styles["Italic"]
    ))

    doc.build(elements)
    buffer.seek(0)

    return buffer.getvalue()