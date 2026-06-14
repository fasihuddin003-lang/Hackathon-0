import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class BaseWatcher(FileSystemEventHandler):
    def on_modified(self, event):
        print(f"[BaseWatcher] Modified: {event.src_path}")

def start_watcher(path):
    event_handler = BaseWatcher()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    print(f"[BaseWatcher] Watching {path}")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()