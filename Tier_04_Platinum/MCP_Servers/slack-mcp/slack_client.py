import logging
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

class SlackClient:
    """
    Slack MCP Server for sending messages, notifications, and managing channels.
    """

    def __init__(self, token):
        self.client = WebClient(token=token)
        logging.basicConfig(level=logging.INFO)

    def send_message(self, channel_id, text, blocks=None):
        try:
            response = self.client.chat_postMessage(
                channel=channel_id,
                text=text,
                blocks=blocks
            )
            logging.info(f"Message sent to channel {channel_id} successfully.")
            return response
        except SlackApiError as e:
            logging.error(f"Slack API Error: {e.response['error']}")
            return None

    def fetch_messages(self, channel_id, limit=50):
        try:
            response = self.client.conversations_history(
                channel=channel_id,
                limit=limit
            )
            messages = response.get("messages", [])
            logging.info(f"Fetched {len(messages)} messages from channel {channel_id}.")
            return messages
        except SlackApiError as e:
            logging.error(f"Slack API Error: {e.response['error']}")
            return []

    def create_channel(self, channel_name):
        try:
            response = self.client.conversations_create(
                name=channel_name
            )
            logging.info(f"Channel '{channel_name}' created successfully.")
            return response
        except SlackApiError as e:
            logging.error(f"Slack API Error: {e.response['error']}")
            return None

    def invite_users(self, channel_id, user_ids):
        try:
            response = self.client.conversations_invite(
                channel=channel_id,
                users=user_ids
            )
            logging.info(f"Users {user_ids} invited to channel {channel_id}.")
            return response
        except SlackApiError as e:
            logging.error(f"Slack API Error: {e.response['error']}")
            return None