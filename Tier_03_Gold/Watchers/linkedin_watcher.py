from base_watcher import BaseWatcher

class LinkedInWatcher(BaseWatcher):
    def on_modified(self, event):
        super().on_modified(event)
        print(f"Gold LinkedIn: {event.src_path}")
