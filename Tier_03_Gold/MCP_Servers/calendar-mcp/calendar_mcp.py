import os
import sys
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from auth import get_calendar_service

load_dotenv(dotenv_path="../../Config/.env")


class CalendarMCP:
    def __init__(self):
        self.calendar_id = os.getenv("CALENDAR_ID", "primary")
        self.service = get_calendar_service()

    def add_event(self, summary: str, start_in_minutes: int = 10, duration_minutes: int = 30, analytics_tag: str = "gold"):
        try:
            start_time = datetime.now(timezone.utc) + timedelta(minutes=start_in_minutes)
            end_time = start_time + timedelta(minutes=duration_minutes)

            event = {
                "summary": f"[{analytics_tag.upper()}] {summary}",
                "description": f"Tier: Gold | Tag: {analytics_tag}",
                "start": {"dateTime": start_time.strftime("%Y-%m-%dT%H:%M:%SZ"), "timeZone": "UTC"},
                "end": {"dateTime": end_time.strftime("%Y-%m-%dT%H:%M:%SZ"), "timeZone": "UTC"},
            }

            created_event = self.service.events().insert(calendarId=self.calendar_id, body=event).execute()
            return f"Gold: Event created - {created_event.get('htmlLink')}"
        except Exception as e:
            return f"Gold: Failed to create event: {e}"


if __name__ == "__main__":
    mcp = CalendarMCP()
    print(mcp.add_event("Test Gold Event"))
