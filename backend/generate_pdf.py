from reportlab.pdfgen import canvas

def generate_pdf(name, time):
    pdf = canvas.Canvas(f"{name}_attendance.pdf")
    pdf.setFont("Helvetica", 20)
    pdf.drawString(100, 750, "Attendance Report")
    pdf.setFont("Helvetica", 14)
    pdf.drawString(100, 700, f"Name: {name}")
    pdf.drawString(100, 680, f"Time: {time}")
    pdf.save()

    return f"{name}_attendance.pdf"
