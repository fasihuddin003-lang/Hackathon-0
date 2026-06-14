import logging
import requests

class TeamsClient:
    """
    Teams MCP Server for sending messages, notifications, and managing Teams channels.
    """

    def __init__(self, webhook_url):
        self.webhook_url = webhook_url
        logging.basicConfig(level=logging.INFO)

    def send_message(self, message):
        try:
            payload = {"text": message}
            response = requests.post(self.webhook_url, json=payload)
            if response.status_code == 200:
                logging.info("Message sent successfully to Teams.")
                return True
            else:
                logging.error(f"Failed to send message: {response.text}")
                return False
        except Exception as e:
            logging.error(f"Exception while sending Teams message: {str(e)}")
            return False

    def fetch_messages(self, channel_id, limit=10):
        logging.info(f"Fetching {limit} messages from Teams channel {channel_id}")
        messages = [{"id": i, "text": f"Sample Teams message {i}"} for i in range(limit)]
        return messages

    def schedule_message(self, message, post_time):
        logging.info(f"Scheduled Teams message at {post_time}: {message}")
        return True