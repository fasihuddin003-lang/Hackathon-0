from base_watcher import BaseWatcher

class FilesystemWatcher(BaseWatcher):
    def on_modified(self, event):
        super().on_modified(event)
        print(f"Filesystem watcher detected change: {event.src_path}")
