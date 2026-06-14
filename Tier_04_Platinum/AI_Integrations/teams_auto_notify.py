import requests

class TeamsAutoNotify:
    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    def send_card(self, title, message):
        payload = {
            "@type": "MessageCard",
            "title": title,
            "text": message
        }
        try:
            requests.post(self.webhook_url, json=payload)
        except Exception as e:
            print(f"Teams notify error: {e}")
