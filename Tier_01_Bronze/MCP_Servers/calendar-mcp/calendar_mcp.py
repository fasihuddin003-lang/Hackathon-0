import os
import sys
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from auth import get_calendar_service

load_dotenv(dotenv_path="../../Config/.env")

CALENDAR_ID = os.getenv("CALENDAR_ID", "primary")

def add_event(summary: str, start_in_minutes: int = 10, duration_minutes: int = 30):
    try:
        service = get_calendar_service()

        start_time = datetime.now(timezone.utc) + timedelta(minutes=start_in_minutes)
        end_time = start_time + timedelta(minutes=duration_minutes)

        event = {
            "summary": summary,
            "start": {"dateTime": start_time.strftime("%Y-%m-%dT%H:%M:%SZ"), "timeZone": "UTC"},
            "end": {"dateTime": end_time.strftime("%Y-%m-%dT%H:%M:%SZ"), "timeZone": "UTC"},
        }

        created_event = service.events().insert(calendarId=CALENDAR_ID, body=event).execute()
        return f"Event created: {created_event.get('htmlLink')}"
    except Exception as e:
        return f"Failed to create event: {e}"

if __name__ == "__main__":
    print(add_event("Test Bronze Event"))
