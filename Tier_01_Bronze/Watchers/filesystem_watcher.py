import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

VAULT_PATH = "../Obsidian_Vault"

class VaultWatcher(FileSystemEventHandler):
    def on_created(self, event):
        print(f"New file created: {event.src_path}")

    def on_modified(self, event):
        print(f"File modified: {event.src_path}")

if __name__ == "__main__":
    event_handler = VaultWatcher()
    observer = Observer()
    observer.schedule(event_handler, path=VAULT_PATH, recursive=True)
    observer.start()
    print(f"Watching {VAULT_PATH} for changes...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
