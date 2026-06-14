from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class BaseWatcher(FileSystemEventHandler):
    def __init__(self, vault_path):
        self.vault_path = vault_path
        self.observer = Observer()

    def start(self):
        self.observer.schedule(self, path=self.vault_path, recursive=True)
        self.observer.start()
        print(f"Watcher started on {self.vault_path}")

    def stop(self):
        self.observer.stop()
        self.observer.join()
