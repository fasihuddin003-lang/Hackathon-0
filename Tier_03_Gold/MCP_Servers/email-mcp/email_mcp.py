import os
import sys
import base64
from email.mime.text import MIMEText

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from auth import get_gmail_service


class EmailMCP:
    def __init__(self, env=None):
        self.env = env or os.environ
        self.email = self.env.get("GMAIL_EMAIL", "")
        self.service = get_gmail_service()

    def send(self, to, subject, body):
        try:
            msg = MIMEText(body)
            msg["To"] = to
            msg["Subject"] = subject
            msg["From"] = self.email
            raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
            self.service.users().messages().send(userId="me", body={"raw": raw}).execute()
            return f"Gold: Email sent to {to}: {subject} [tracked]"
        except Exception as e:
            return f"Gold: Email failed: {e}"
