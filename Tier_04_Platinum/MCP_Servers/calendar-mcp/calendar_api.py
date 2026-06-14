from datetime import datetime, timedelta

class CalendarAPI:
    def create_event(self, summary, start_time=None, duration=60):
        start = start_time or datetime.now()
        end = start + timedelta(minutes=duration)
        return {
            "summary": summary,
            "start": start.isoformat(),
            "end": end.isoformat(),
            "status": "confirmed"
        }

    def list_events(self, date=None):
        return [{"summary": "Sample Event", "date": str(date or datetime.now().date())}]
