import os
import sys
import time
import threading
from dotenv import load_dotenv

BASE = os.path.join(os.path.dirname(__file__), "..")
WATCHERS = os.path.join(BASE, "Watchers")
AI_DIR = os.path.join(BASE, "AI_Integrations")
ANALYTICS_DIR = os.path.join(BASE, "Analytics")
for p in [BASE, WATCHERS, AI_DIR, ANALYTICS_DIR]:
    sys.path.insert(0, p)

from Watchers.github_watcher import GitHubWatcher
from AI_Integrations.email_auto_reply import EmailAutoReply
from AI_Integrations.slack_auto_notify import SlackAutoNotify
from AI_Integrations.teams_auto_notify import TeamsAutoNotify
from AI_Integrations.social_auto_post import SocialAutoPost
from AI_Integrations.whatsapp_auto_reply import WhatsAppAutoReply
from AI_Integrations.github_auto_actions import GitHubAutoActions
from Analytics.reports import PlatinumReport
from Analytics.predictive_models import PredictiveModel

load_dotenv(dotenv_path=os.path.join("..", "Config", ".env"))

class PlatinumOrchestrator:
    def __init__(self):
        self.github_watcher = GitHubWatcher(
            os.getenv("GITHUB_REPO_OWNER", "owner"),
            os.getenv("GITHUB_REPO_NAME", "repo"),
            os.getenv("GITHUB_TOKEN")
        )
        self.email_auto = EmailAutoReply(
            os.getenv("GMAIL_EMAIL", ""),
            os.getenv("GMAIL_EMAIL", "")
        )
        self.slack_notify = SlackAutoNotify(os.getenv("SLACK_BOT_TOKEN", ""))
        self.teams_notify = TeamsAutoNotify(os.getenv("TEAMS_WEBHOOK_URL", ""))
        self.social_auto = SocialAutoPost()
        self.whatsapp_auto = WhatsAppAutoReply("", "")
        self.github_actions = GitHubAutoActions(
            os.getenv("GITHUB_TOKEN", ""),
            os.getenv("GITHUB_REPO_OWNER", "owner"),
            os.getenv("GITHUB_REPO_NAME", "repo")
        )
        self.predictor = PredictiveModel()
        self.reporter = PlatinumReport("Platinum AI Report")

    def run(self):
        print("Platinum Orchestrator starting all AI services...")
        threads = [
            threading.Thread(target=self.github_watcher.watch, daemon=True),
        ]
        for t in threads:
            t.start()
        print("All Platinum AI services running. Ctrl+C to stop.")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Shutting down Platinum Orchestrator.")

if __name__ == "__main__":
    orch = PlatinumOrchestrator()
    orch.run()
