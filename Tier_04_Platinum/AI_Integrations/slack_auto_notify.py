from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


class SlackAutoNotify:
    def __init__(self, bot_token):
        self.bot_token = bot_token
        self.client = None
        if bot_token and bot_token != "your_slack_bot_token":
            self.client = WebClient(token=bot_token)

    def send_notification(self, channel, message):
        if self.client:
            try:
                self.client.chat_postMessage(channel=channel, text=message)
            except SlackApiError as e:
                print(f"Slack error: {e.response['error']}")
        else:
            print(f"[Mock] Slack notification to #{channel}: {message}")

    def notify_team(self, message):
        self.send_notification("general", f"[AI Employee] {message}")
