from base_watcher import BaseWatcher

class SlackWatcher(BaseWatcher):
    def watch(self):
        print(f"Watching Slack channels... (vault: {self.vault_path})")
