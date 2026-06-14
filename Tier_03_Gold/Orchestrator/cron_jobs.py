import schedule
import time
from Analytics.reports import ReportGenerator

def generate_daily_report():
    report = ReportGenerator("Daily Analytics Report")
    summary = report.generate_summary("All systems operational.")
    print(summary)

schedule.every().day.at("08:00").do(generate_daily_report)

while True:
    schedule.run_pending()
    time.sleep(60)
