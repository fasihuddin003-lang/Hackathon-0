import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os

class VaultEventHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"[CREATED] File created: {event.src_path}")

    def on_modified(self, event):
        if not event.is_directory:
            print(f"[MODIFIED] File modified: {event.src_path}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"[DELETED] File deleted: {event.src_path}")


class FileSystemWatcher:
    def __init__(self, path_to_watch):
        self.path_to_watch = os.path.abspath(path_to_watch)
        self.event_handler = VaultEventHandler()
        self.observer = Observer()

    def start(self):
        print(f"Starting filesystem watcher on: {self.path_to_watch}")
        self.observer.schedule(self.event_handler, self.path_to_watch, recursive=True)
        self.observer.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        print("Stopping filesystem watcher...")
        self.observer.stop()
        self.observer.join()


if __name__ == "__main__":
    vault_path = "../Obsidian_Vault"
    watcher = FileSystemWatcher(vault_path)
    watcher.start()