import time
import os
from dotenv import load_dotenv
from Watchers.gmail_watcher import check_inbox
from Watchers.whatsapp_watcher import check_whatsapp_messages
from Watchers.filesystem_watcher import VaultWatcher
from watchdog.observers import Observer
from datetime import datetime

load_dotenv(dotenv_path="../Config/.env")
WATCH_INTERVAL = int(os.getenv("WATCH_INTERVAL", 10))
LOG_FILE = os.getenv("LOG_FILE", "orchestrator.log")

def log(message: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} - {message}\n")
    print(f"{timestamp} - {message}")

def run_watchers():
    observer = Observer()
    observer.schedule(VaultWatcher(), path="../Obsidian_Vault", recursive=True)
    observer.start()

    try:
        while True:
            for email_msg in check_inbox():
                log(f"Gmail: {email_msg}")

            for wa_msg in check_whatsapp_messages():
                log(f"WhatsApp: {wa_msg}")

            time.sleep(WATCH_INTERVAL)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    run_watchers()
