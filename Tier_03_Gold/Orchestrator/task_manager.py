class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, priority="medium"):
        self.tasks.append({"title": title, "priority": priority, "status": "pending"})

    def complete_task(self, title):
        for t in self.tasks:
            if t["title"] == title:
                t["status"] = "done"

    def list_pending(self):
        return [t for t in self.tasks if t["status"] == "pending"]
