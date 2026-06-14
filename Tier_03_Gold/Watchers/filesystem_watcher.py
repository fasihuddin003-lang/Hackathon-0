from base_watcher import BaseWatcher

class FilesystemWatcher(BaseWatcher):
    def on_modified(self, event):
        super().on_modified(event)
        print(f"Gold Filesystem: {event.src_path}")
