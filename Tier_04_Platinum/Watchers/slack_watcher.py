import os
import time
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

class SlackWatcher:
    def __init__(self, token: str, channels: list, poll_interval: int = 60):
        self.client = WebClient(token=token)
        self.channels = channels
        self.poll_interval = poll_interval
        self.last_timestamps = {channel: None for channel in channels}

    def fetch_latest_messages(self, channel: str):
        try:
            response = self.client.conversations_history(
                channel=channel,
                limit=5,
                oldest=self.last_timestamps.get(channel)
            )
            messages = response.get("messages", [])
            if messages:
                self.last_timestamps[channel] = messages[0]["ts"]
            return messages[::-1]
        except SlackApiError as e:
            print(f"Error fetching messages from {channel}: {e}")
            return []

    def watch(self):
        print("Starting Slack watcher...")
        try:
            while True:
                for channel in self.channels:
                    messages = self.fetch_latest_messages(channel)
                    for msg in messages:
                        user = msg.get("user", "unknown")
                        text = msg.get("text", "")
                        ts = msg.get("ts", "")
                        print(f"[SLACK][{channel}] {user}: {text} (ts: {ts})")
                time.sleep(self.poll_interval)
        except KeyboardInterrupt:
            print("Stopping Slack watcher...")

if __name__ == "__main__":
    SLACK_TOKEN = os.getenv("SLACK_TOKEN")
    CHANNELS = ["C1234567890", "C0987654321"]
    watcher = SlackWatcher(token=SLACK_TOKEN, channels=CHANNELS, poll_interval=30)
    watcher.watch()