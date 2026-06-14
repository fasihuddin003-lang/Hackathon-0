import os
import sys
import base64
from email.mime.text import MIMEText

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from auth import get_gmail_service

from dotenv import load_dotenv

load_dotenv(dotenv_path="../../Config/.env")

EMAIL = os.getenv("GMAIL_EMAIL")


def send_email(to_address: str, subject: str, body: str):
    try:
        service = get_gmail_service()
        msg = MIMEText(body)
        msg["To"] = to_address
        msg["Subject"] = subject
        msg["From"] = EMAIL
        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
        service.users().messages().send(userId="me", body={"raw": raw}).execute()
        return f"Email sent to {to_address} successfully!"
    except Exception as e:
        return f"Failed to send email: {e}"


if __name__ == "__main__":
    result = send_email("test@example.com", "Test Subject", "Hello from Bronze MCP Server!")
    print(result)
