import requests


class SocialMCP:
    def __init__(self):
        self.session = requests.Session()

    def post_linkedin(self, content):
        # LinkedIn API requires OAuth 2.0 — placeholder for now
        print(f"[Mock] LinkedIn: {content[:50]}...")
        return f"Silver: LinkedIn post created: {content[:50]}..."

    def post_twitter(self, content):
        # Twitter API v2 requires OAuth 2.0 — placeholder for now
        print(f"[Mock] Twitter: {content[:50]}...")
        return f"Silver: Twitter post created: {content[:50]}..."
