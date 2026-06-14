from twilio.rest import Client


class WhatsAppAutoReply:
    def __init__(self, account_sid, auth_token, from_phone=None):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_phone = from_phone
        self.client = None
        if account_sid and auth_token and account_sid != "your_account_sid":
            self.client = Client(account_sid, auth_token)

    def auto_reply(self, from_number, message):
        reply = f"Auto-reply: Thanks for your message. I'll respond shortly."
        if self.client and self.from_phone:
            self.client.messages.create(
                body=reply,
                from_=self.from_phone,
                to=from_number
            )
        print(f"Auto-replied to {from_number}: {reply}")
        return reply
