import time
from task_manager import TaskManager
from Watchers import filesystem_watcher


class Watchdog:
    """
    Platinum-tier Watchdog:
    Monitors all Watchers and triggers tasks via TaskManager automatically.
    """

    def __init__(self, poll_interval=10):
        self.poll_interval = poll_interval
        self.task_manager = TaskManager()
        self.active_watchers = list(self.task_manager.watchers.keys())

    def monitor(self):
        print("[Watchdog] Starting monitoring loop...")
        try:
            while True:
                for watcher_name in self.active_watchers:
                    print(f"[Watchdog] Checking watcher: {watcher_name}")
                    self.task_manager.execute_task(watcher_name)
                self.task_manager.execute_task("periodic_task")
                time.sleep(self.poll_interval)
        except KeyboardInterrupt:
            print("[Watchdog] Stopped by user.")
        except Exception as e:
            print(f"[Watchdog] Error: {e}")


if __name__ == "__main__":
    wd = Watchdog(poll_interval=15)
    wd.monitor()