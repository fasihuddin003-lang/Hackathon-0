# Personal AI Employee – Hackathon 0 (2026)

Build autonomous FTEs (Full-Time Equivalents) using Python, AI integrations, and workflow orchestration.

## Tiers

| Tier | Features |
|------|----------|
| **Bronze** | Gmail, WhatsApp, filesystem watchers + basic MCP servers (email, browser, calendar) |
| **Silver** | Adds LinkedIn automation, social MCP, scheduler/cron jobs, business templates |
| **Gold** | Adds Slack integration, analytics (cleaning, reports, visualization), task manager, KPI tracking |
| **Platinum** | Full AI automation: Teams & GitHub integrations, predictive analytics, AI-powered auto-replies & summaries |

## Setup

```bash
python -m venv venv
venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in API keys.

## Structure

```
Tier_01_Bronze/     Config/ Watchers/ MCP_Servers/ Orchestrator/ Obsidian_Vault/
Tier_02_Silver/     +Templates/ +social-mcp +cron_jobs +LinkedIn watcher
Tier_03_Gold/       +Analytics/ +slack-mcp +task_manager +KPI templates
Tier_04_Platinum/   +AI_Integrations/ +github-mcp +teams-mcp +predictive_models
```
