import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class GoldWatchdog(FileSystemEventHandler):
    def on_any_event(self, event):
        print(f"Gold Watchdog: {event.event_type} - {event.src_path}")

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(GoldWatchdog(), path="../Obsidian_Vault", recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
