from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
import datetime
import time

class CronJobs:
    def __init__(self, task_manager):
        self.task_manager = task_manager
        self.scheduler = BackgroundScheduler()

    def start(self):
        print("[CronJobs] Starting scheduled jobs...")

        self.scheduler.add_job(
            func=self.run_periodic_task,
            trigger=IntervalTrigger(minutes=10),
            id="periodic_task",
            name="Run periodic tasks every 10 minutes",
            replace_existing=True
        )

        self.scheduler.add_job(
            func=self.run_daily_report,
            trigger='cron',
            hour=8,
            minute=0,
            id="daily_report",
            name="Daily analytics report",
            replace_existing=True
        )

        self.scheduler.start()
        print("[CronJobs] Scheduler started.")

    def stop(self):
        print("[CronJobs] Shutting down scheduler...")
        self.scheduler.shutdown(wait=False)
        print("[CronJobs] Scheduler stopped.")

    def run_periodic_task(self):
        print(f"[CronJobs] Running periodic task at {datetime.datetime.now()}")
        self.task_manager.execute_task("periodic_task")

    def run_daily_report(self):
        print(f"[CronJobs] Running daily report at {datetime.datetime.now()}")
        self.task_manager.execute_task("daily_report")