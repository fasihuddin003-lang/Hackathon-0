from datetime import datetime

class ReportGenerator:
    def __init__(self, title):
        self.title = title
        self.date = datetime.now().isoformat()

    def generate_summary(self, data):
        return f"# {self.title}\n**Date:** {self.date}\n\n{data}"
