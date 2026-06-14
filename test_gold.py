import sys, os
sys.path.insert(0, "Tier_03_Gold/Orchestrator")
sys.path.insert(0, "Tier_03_Gold/Watchers")
sys.path.insert(0, "Tier_03_Gold/Analytics")
sys.path.insert(0, "Tier_03_Gold/MCP_Servers/slack-mcp")

from task_manager import TaskManager
from reports import ReportGenerator
from slack_mcp import SlackMCP

print("=== GOLD TIER TEST ===")

tm = TaskManager()
tm.add_task("Setup Slack", "high")
tm.add_task("Test Analytics", "medium")
print(f"Tasks: {len(tm.list_pending())} pending")
tm.complete_task("Test Analytics")
print(f"After complete: {len(tm.list_pending())} pending")

r = ReportGenerator("Gold Report")
print(f"Report: {r.generate_summary('Gold working!')[:60]}...")

s = SlackMCP()
print(f"Slack MCP: {s.send_message('general', 'test')}")
print(f"Channels: {s.list_channels()}")

print("\nGOLD TIER: All components working!")
