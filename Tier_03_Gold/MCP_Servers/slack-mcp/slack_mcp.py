class SlackMCP:
    def send_message(self, channel, message):
        return f"Gold: Slack message sent to #{channel}: {message[:50]}..."

    def list_channels(self):
        return ["general", "random", "analytics", "alerts"]
