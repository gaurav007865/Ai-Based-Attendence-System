from email.message import EmailMessage
import smtplib
import os


def send_email(to_email, pdf_file):
    """
    Send attendance PDF to user's email
    """

    # Your Gmail
    sender_email = "kanadegauravgk@gmail.com"
    sender_password = "gaurav@123"   # NOT gmail password (app password)

    msg = EmailMessage()
    msg["Subject"] = "Your Attendance Report"
    msg["From"] = sender_email
    msg["To"] = to_email
    msg.set_content("Attached is your attendance report.")

    # PDF Attach
    with open(pdf_file, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(pdf_file)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename=file_name
    )

    # SMTP Server
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

    print(f"Email sent to {to_email}")
