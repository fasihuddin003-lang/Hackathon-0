import datetime
import threading
from MCP_Servers import email_mcp, browser_mcp, calendar_mcp, slack_mcp, teams_mcp, github_mcp, social_mcp
from Watchers import gmail_watcher, whatsapp_watcher, linkedin_watcher, slack_watcher, teams_watcher, github_watcher, filesystem_watcher
from Analytics import reports, data_cleaning, visualization
from AI_Integrations import email_auto_reply, whatsapp_auto_reply, social_auto_post, slack_auto_notify, teams_auto_notify, github_auto_actions


class TaskManager:
    def __init__(self):
        self.mcp_servers = {
            "email": email_mcp.EmailMCP(),
            "browser": browser_mcp.BrowserMCP(),
            "calendar": calendar_mcp.CalendarMCP(),
            "slack": slack_mcp.SlackMCP(),
            "teams": teams_mcp.TeamsMCP(),
            "github": github_mcp.GithubMCP(),
            "social": social_mcp.SocialMCP()
        }

        self.watchers = {
            "gmail": gmail_watcher.GmailWatcher(),
            "whatsapp": whatsapp_watcher.WhatsappWatcher(),
            "linkedin": linkedin_watcher.LinkedinWatcher(),
            "slack": slack_watcher.SlackWatcher(),
            "teams": teams_watcher.TeamsWatcher(),
            "github": github_watcher.GithubWatcher(),
            "filesystem": filesystem_watcher.FilesystemWatcher()
        }

        self.analytics_modules = {
            "reports": reports,
            "data_cleaning": data_cleaning,
            "visualization": visualization
        }

        self.ai_modules = {
            "email_auto_reply": email_auto_reply,
            "whatsapp_auto_reply": whatsapp_auto_reply,
            "social_auto_post": social_auto_post,
            "slack_auto_notify": slack_auto_notify,
            "teams_auto_notify": teams_auto_notify,
            "github_auto_actions": github_auto_actions
        }

    def execute_task(self, task_name, *args, **kwargs):
        print(f"[TaskManager] Executing task: {task_name} at {datetime.datetime.now()}")

        if task_name in self.mcp_servers:
            threading.Thread(target=self.mcp_servers[task_name].run, args=args, kwargs=kwargs).start()
        elif task_name in self.watchers:
            threading.Thread(target=self.watchers[task_name].run, args=args, kwargs=kwargs).start()
        elif task_name in self.analytics_modules:
            threading.Thread(target=self.analytics_modules[task_name].run, args=args, kwargs=kwargs).start()
        elif task_name in self.ai_modules:
            threading.Thread(target=self.ai_modules[task_name].run, args=args, kwargs=kwargs).start()
        elif task_name == "periodic_task":
            for watcher in self.watchers.values():
                threading.Thread(target=watcher.run).start()
            for server in self.mcp_servers.values():
                threading.Thread(target=server.run).start()
        elif task_name == "daily_report":
            threading.Thread(target=self.analytics_modules["reports"].generate_daily_report).start()
        else:
            print(f"[TaskManager] Task '{task_name}' not found.")


if __name__ == "__main__":
    manager = TaskManager()
    manager.execute_task("periodic_task")
    manager.execute_task("daily_report")