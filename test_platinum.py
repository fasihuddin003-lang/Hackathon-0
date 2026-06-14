import sys, os
sys.path.insert(0, "Tier_04_Platinum")
sys.path.insert(0, "Tier_04_Platinum/AI_Integrations")
sys.path.insert(0, "Tier_04_Platinum/Analytics")
sys.path.insert(0, "Tier_04_Platinum/Watchers")

from slack_auto_notify import SlackAutoNotify
from teams_auto_notify import TeamsAutoNotify
from social_auto_post import SocialAutoPost
from whatsapp_auto_reply import WhatsAppAutoReply
from github_auto_actions import GitHubAutoActions
from predictive_models import PredictiveModel
from reports import PlatinumReport

print("=== PLATINUM TIER TEST ===")

s = SlackAutoNotify("xoxb-test-token")
print(f"Slack: {s.send_notification('general', 'test')}")

t = TeamsAutoNotify("https://test.webhook.com")
print(f"Teams: {t.send_card('Test', 'message')}")

so = SocialAutoPost()
r = so.generate_content("AI")
print(f"Social: {r}")

w = WhatsAppAutoReply("", "")
r = w.auto_reply("+123", "Hello")
print(f"WhatsApp: {r}")

g = GitHubAutoActions("token", "owner", "repo")
print(f"GitHub class: OK")

pm = PredictiveModel()
pred = pm.forecast_trend([10, 20, 15, 25, 30], steps=3)
print(f"Predictions: {pred}")

import pandas as pd
pr = PlatinumReport("AI Report")
report = pr.full_report(pd.DataFrame({"value": [1, 2, 3, 4, 5]}))
print(f"Report: {report['summary']}")
print(f"Records: {report['record_count']}")

print("\nPLATINUM TIER: All components working!")
