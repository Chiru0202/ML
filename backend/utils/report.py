from reportlab.platypus import SimpleDocTemplate, Paragraph

def generate_report(data):
    file_path = "report.pdf"

    doc = SimpleDocTemplate(file_path)

    content = []
    content.append(Paragraph(f"Final Decision: {data['final_decision']}"))

    doc.build(content)

    return file_path