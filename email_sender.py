import smtplib
from email.message import EmailMessage
from config import Config
import mimetypes
import os

def send_email(subject: str, body: str, attachments: list = None):
    """Send an email with optional attachments."""
    if not Config.EMAIL_USER or not Config.EMAIL_PASSWORD:
        print("Email credentials missing. Skipping email sending.")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = Config.EMAIL_USER
    msg["To"] = ", ".join(Config.RECIPIENTS)
    msg.set_content(body)

    for file_path in attachments or []:
        if not os.path.exists(file_path):
            continue
            
        ctype, encoding = mimetypes.guess_type(file_path)
        if ctype is None or encoding is not None:
            ctype = "application/octet-stream"
        maintype, subtype = ctype.split('/', 1)
        
        try:
            with open(file_path, "rb") as fp:
                msg.add_attachment(
                    fp.read(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=os.path.basename(file_path)
                )
        except Exception as e:
            print(f"Error attaching {file_path}: {e}")

    try:
        with smtplib.SMTP(Config.SMTP_SERVER, Config.SMTP_PORT) as server:
            server.starttls()
            server.login(Config.EMAIL_USER, Config.EMAIL_PASSWORD)
            server.send_message(msg)
            print("Email sent successfully.")
    except Exception as e:
        print(f"Error sending email: {e}")
