import os
import sys
import importlib.util

BASE = os.path.join(os.path.dirname(__file__), "..")
WATCHERS = os.path.join(BASE, "Watchers")
sys.path.insert(0, BASE)
sys.path.insert(0, WATCHERS)

from Watchers.gmail_watcher import GmailWatcher
from Watchers.whatsapp_watcher import WhatsAppWatcher
from Watchers.linkedin_watcher import LinkedInWatcher
from Watchers.slack_watcher import SlackWatcher
from Watchers.filesystem_watcher import FilesystemWatcher
from Analytics.reports import ReportGenerator
from Analytics.data_cleaning import clean_data
from Analytics.visualization import create_bar_chart
from dotenv import load_dotenv


def _import_mcp(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MODULES_DIR = os.path.join(BASE, "MCP_Servers")
email_mod = _import_mcp("email_mcp", os.path.join(MODULES_DIR, "email-mcp", "email_mcp.py"))
browser_mod = _import_mcp("browser_mcp", os.path.join(MODULES_DIR, "browser-mcp", "browser_mcp.py"))
calendar_mod = _import_mcp("calendar_mcp", os.path.join(MODULES_DIR, "calendar-mcp", "calendar_mcp.py"))
social_mod = _import_mcp("social_mcp", os.path.join(MODULES_DIR, "social-mcp", "social_mcp.py"))
slack_mod = _import_mcp("slack_mcp", os.path.join(MODULES_DIR, "slack-mcp", "slack_mcp.py"))

EmailMCP = email_mod.EmailMCP
BrowserMCP = browser_mod.BrowserMCP
CalendarMCP = calendar_mod.CalendarMCP
SocialMCP = social_mod.SocialMCP
SlackMCP = slack_mod.SlackMCP

load_dotenv(dotenv_path=os.path.join("..", "Config", ".env"))


class GoldOrchestrator:
    def __init__(self):
        self.slack_mcp = SlackMCP()
        self.email_mcp = EmailMCP()
        self.browser_mcp = BrowserMCP()
        self.calendar_mcp = CalendarMCP()
        self.social_mcp = SocialMCP()
        self.reporter = ReportGenerator("Gold Analytics")

    def run(self):
        vault_path = os.path.join(BASE, "Obsidian_Vault")
        watchers = [
            GmailWatcher(vault_path),
            WhatsAppWatcher(vault_path),
            LinkedInWatcher(vault_path),
            SlackWatcher(vault_path),
            FilesystemWatcher(vault_path),
        ]
        for w in watchers:
            w.start()
        print("Gold Orchestrator running. Ctrl+C to stop.")
        try:
            import time
            while True:
                time.sleep(5)
        except KeyboardInterrupt:
            for w in watchers:
                w.stop()


if __name__ == "__main__":
    orch = GoldOrchestrator()
    orch.run()
