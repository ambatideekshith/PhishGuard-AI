from reportlab.pdfgen import canvas


def create_report(url,result):

    filename="reports/report.pdf"


    pdf=canvas.Canvas(filename)


    pdf.drawString(
    100,750,
    "PhishGuard AI Report"
    )


    pdf.drawString(
    100,700,
    "URL: "+url
    )


    pdf.drawString(
    100,650,
    "Result: "+result
    )


    pdf.save()


    return filename
