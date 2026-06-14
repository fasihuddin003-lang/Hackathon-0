import os
import time
import requests

class TeamsWatcher:
    def __init__(self, access_token: str, team_id: str, channels: list, poll_interval: int = 60):
        self.access_token = access_token
        self.team_id = team_id
        self.channels = channels
        self.poll_interval = poll_interval
        self.last_timestamps = {channel: None for channel in channels}

    def fetch_latest_messages(self, channel_id: str):
        headers = {"Authorization": f"Bearer {self.access_token}"}
        url = f"https://graph.microsoft.com/v1.0/teams/{self.team_id}/channels/{channel_id}/messages"
        params = {"top": 5}
        if self.last_timestamps.get(channel_id):
            params["since"] = self.last_timestamps[channel_id]

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            messages = response.json().get("value", [])
            if messages:
                self.last_timestamps[channel_id] = messages[0]["createdDateTime"]
            return messages[::-1]
        except requests.RequestException as e:
            print(f"Error fetching messages from Teams channel {channel_id}: {e}")
            return []

    def watch(self):
        print("Starting Teams watcher...")
        try:
            while True:
                for channel in self.channels:
                    messages = self.fetch_latest_messages(channel)
                    for msg in messages:
                        sender = msg.get("from", {}).get("user", {}).get("displayName", "unknown")
                        text = msg.get("body", {}).get("content", "")
                        ts = msg.get("createdDateTime", "")
                        print(f"[TEAMS][{channel}] {sender}: {text} (ts: {ts})")
                time.sleep(self.poll_interval)
        except KeyboardInterrupt:
            print("Stopping Teams watcher...")

if __name__ == "__main__":
    ACCESS_TOKEN = os.getenv("TEAMS_ACCESS_TOKEN")
    TEAM_ID = os.getenv("TEAMS_TEAM_ID")
    CHANNELS = ["19:exampleChannelId1@thread.tacv2", "19:exampleChannelId2@thread.tacv2"]
    watcher = TeamsWatcher(access_token=ACCESS_TOKEN, team_id=TEAM_ID, channels=CHANNELS, poll_interval=30)
    watcher.watch()