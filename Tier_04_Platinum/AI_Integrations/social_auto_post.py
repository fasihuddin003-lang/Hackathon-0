class SocialAutoPost:
    def __init__(self):
        self.platforms = ["linkedin", "twitter"]

    def generate_content(self, topic):
        return f"AI-generated insight about {topic} #AI #Automation"

    def post_to_all(self, topic):
        content = self.generate_content(topic)
        for platform in self.platforms:
            print(f"Posted to {platform}: {content}")
