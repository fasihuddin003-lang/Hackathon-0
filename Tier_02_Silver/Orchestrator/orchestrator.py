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
from Watchers.filesystem_watcher import FilesystemWatcher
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

EmailMCP = email_mod.EmailMCP
BrowserMCP = browser_mod.BrowserMCP
CalendarMCP = calendar_mod.CalendarMCP
SocialMCP = social_mod.SocialMCP

load_dotenv(dotenv_path=os.path.join("..", "Config", ".env"))

class Orchestrator:
    def __init__(self):
        self.email_mcp = EmailMCP(os.environ)
        self.browser_mcp = BrowserMCP()
        self.calendar_mcp = CalendarMCP()
        self.social_mcp = SocialMCP()

    def run_watchers(self):
        vault_path = os.path.join(os.path.dirname(__file__), "..", "Obsidian_Vault")
        gmail = GmailWatcher(vault_path)
        whatsapp = WhatsAppWatcher(vault_path)
        linkedin = LinkedInWatcher(vault_path)
        fs = FilesystemWatcher(vault_path)
        gmail.start()
        whatsapp.start()
        linkedin.start()
        fs.start()
        print("All Silver watchers started. Press Ctrl+C to stop.")
        try:
            import time
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            gmail.stop()
            whatsapp.stop()
            linkedin.stop()
            fs.stop()

if __name__ == "__main__":
    orch = Orchestrator()
    orch.run_watchers()
