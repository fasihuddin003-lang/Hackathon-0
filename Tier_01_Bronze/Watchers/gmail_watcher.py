import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from auth import get_gmail_service

from dotenv import load_dotenv

load_dotenv(dotenv_path="../Config/.env")

def check_inbox():
    try:
        service = get_gmail_service()
        results = service.users().messages().list(userId="me", labelIds=["INBOX"], maxResults=5).execute()
        messages = results.get("messages", [])

        new_emails = []
        for msg in messages:
            msg_data = service.users().messages().get(userId="me", id=msg["id"], format="metadata").execute()
            headers = msg_data.get("payload", {}).get("headers", [])
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "(No Subject)")
            from_ = next((h["value"] for h in headers if h["name"] == "From"), "(Unknown)")
            date = next((h["value"] for h in headers if h["name"] == "Date"), "")
            new_emails.append(f"{date} - From: {from_} - Subject: {subject}")

        return new_emails

    except Exception as e:
        return [f"Error checking Gmail: {e}"]

if __name__ == "__main__":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    for email_info in check_inbox():
        print(email_info)
