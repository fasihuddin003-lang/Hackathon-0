import os
import sys
import base64
from email.mime.text import MIMEText

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from auth import get_gmail_service


class EmailAutoReply:
    def __init__(self, email_addr, password=None):
        self.email_addr = email_addr
        self.service = get_gmail_service()

    def generate_reply(self, original_subject, original_body):
        return f"Thank you for your message regarding '{original_subject}'. I will get back to you shortly."

    def _create_message(self, to, subject, body):
        msg = MIMEText(body)
        msg["To"] = to
        msg["Subject"] = f"Re: {subject}"
        msg["From"] = self.email_addr
        raw = base64.urlsafe_b64encode(msg.as_bytes()).decode()
        return {"raw": raw}

    def auto_reply(self):
        results = self.service.users().messages().list(
            userId="me", labelIds=["INBOX", "UNREAD"], maxResults=10
        ).execute()
        messages = results.get("messages", [])

        for msg in messages:
            data = self.service.users().messages().get(
                userId="me", id=msg["id"], format="metadata"
            ).execute()
            headers = data.get("payload", {}).get("headers", [])
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "")
            from_ = next((h["value"] for h in headers if h["name"] == "From"), "")
            reply_body = self.generate_reply(subject, "")
            reply_msg = self._create_message(from_, subject, reply_body)
            self.service.users().messages().send(userId="me", body=reply_msg).execute()
            print(f"Auto-replied to {from_} re: {subject}")
