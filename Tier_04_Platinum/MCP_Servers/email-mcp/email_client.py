import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailClient:
    def __init__(self, email_addr, password):
        self.email_addr = email_addr
        self.password = password

    def send(self, to, subject, body):
        msg = MIMEMultipart()
        msg['From'] = self.email_addr
        msg['To'] = to
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        server.login(self.email_addr, self.password)
        server.send_message(msg)
        server.quit()
        return True

    def fetch_unread(self):
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(self.email_addr, self.password)
        mail.select("inbox")
        status, messages = mail.search(None, '(UNSEEN)')
        emails = []
        for e_id in messages[0].split():
            status, msg_data = mail.fetch(e_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            emails.append({
                "from": msg["from"],
                "subject": msg["subject"],
                "date": msg["date"]
            })
        mail.logout()
        return emails
