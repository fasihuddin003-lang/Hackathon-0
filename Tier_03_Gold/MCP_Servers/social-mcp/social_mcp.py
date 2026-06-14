import requests


class SocialMCP:
    def __init__(self):
        self.session = requests.Session()

    def post(self, platform, content):
        print(f"[Mock] Gold: Posted to {platform}: {content[:50]}...")
        return f"Gold: Posted to {platform}: {content[:50]}..."
