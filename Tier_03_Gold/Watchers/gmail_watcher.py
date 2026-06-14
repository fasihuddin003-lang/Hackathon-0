import os
import sys
import threading
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from auth import get_gmail_service


class GmailWatcher:
    def __init__(self, vault_path):
        self.vault_path = vault_path
        self._running = False
        self._thread = None
        self._last_check = []

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._poll, daemon=True)
        self._thread.start()
        print("Gold GmailWatcher started")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=5)
        print("Gold GmailWatcher stopped")

    def _poll(self):
        service = get_gmail_service()
        while self._running:
            try:
                results = service.users().messages().list(
                    userId="me", labelIds=["INBOX", "UNREAD"], maxResults=5
                ).execute()
                messages = results.get("messages", [])
                new = []
                for msg in messages:
                    msg_data = service.users().messages().get(
                        userId="me", id=msg["id"], format="metadata"
                    ).execute()
                    headers = msg_data.get("payload", {}).get("headers", [])
                    subject = next((h["value"] for h in headers if h["name"] == "Subject"), "(No Subject)")
                    from_ = next((h["value"] for h in headers if h["name"] == "From"), "(Unknown)")
                    new.append(f"From: {from_} - Subject: {subject}")

                if new and new != self._last_check:
                    for item in new:
                        print(f"[Gold NEW EMAIL] {item}")
                    self._last_check = new

            except Exception as e:
                print(f"Gold Gmail error: {e}")

            time.sleep(30)


if __name__ == "__main__":
    w = GmailWatcher("..\\Obsidian_Vault")
    w.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        w.stop()
