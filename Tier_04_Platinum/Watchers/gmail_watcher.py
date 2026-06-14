import os
import sys
import time
import base64

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from auth import get_gmail_service


class GmailWatcher:
    def __init__(self, poll_interval=60):
        self.poll_interval = poll_interval
        self.last_message_id = None
        self.service = get_gmail_service()

    def fetch_latest_email(self):
        results = self.service.users().messages().list(userId='me', maxResults=1, labelIds=['INBOX']).execute()
        messages = results.get('messages', [])
        if not messages:
            return None
        msg_id = messages[0]['id']
        message = self.service.users().messages().get(userId='me', id=msg_id).execute()
        subject = ''
        sender = ''
        for header in message['payload']['headers']:
            if header['name'] == 'Subject':
                subject = header['value']
            if header['name'] == 'From':
                sender = header['value']
        body = ''
        if 'data' in message['payload']['body']:
            body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode('utf-8')
        return msg_id, sender, subject, body

    def watch(self):
        print("Starting Gmail watcher...")
        while True:
            try:
                latest_email = self.fetch_latest_email()
                if latest_email:
                    msg_id, sender, subject, body = latest_email
                    if msg_id != self.last_message_id:
                        print(f"[NEW EMAIL] From: {sender}, Subject: {subject}")
                        self.last_message_id = msg_id
                time.sleep(self.poll_interval)
            except KeyboardInterrupt:
                print("Stopping Gmail watcher...")
                break
            except Exception as e:
                print(f"Error in Gmail watcher: {e}")
                time.sleep(self.poll_interval)


if __name__ == "__main__":
    watcher = GmailWatcher(poll_interval=30)
    watcher.watch()