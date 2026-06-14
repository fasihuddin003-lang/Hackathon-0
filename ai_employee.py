import os, sys, asyncio, time, base64, threading, json
from datetime import datetime
from email.mime.text import MIMEText
from dotenv import load_dotenv

BASE = os.path.dirname(__file__)
ENV = os.path.join(BASE, "Tier_04_Platinum", "Config", ".env")
load_dotenv(ENV)

GMAIL = os.getenv("GMAIL_EMAIL")
PROFILE = os.path.join(BASE, "whatsapp_profile")
DRAFTS_DIR = os.path.join(BASE, "drafts")
os.makedirs(DRAFTS_DIR, exist_ok=True)

# === Draft Save ===

def save_draft(platform, sender, subject, original_msg, draft_reply):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    fname = f"{platform}_{sender[:20]}_{ts}.json".replace(" ", "_").replace("<", "").replace(">", "")
    fpath = os.path.join(DRAFTS_DIR, fname)
    data = {
        "platform": platform,
        "sender": sender,
        "subject": subject,
        "original": original_msg,
        "draft": draft_reply,
        "timestamp": datetime.now().isoformat(),
        "status": "pending"
    }
    with open(fpath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"[DRAFT] Saved: {fname}")

# === AI Reply Engine ===

SKIP_DOMS = ["no-reply@", "noreply@", "notifications@", "accounts.google.com"]

def ai_reply(name, msg, platform="whatsapp"):
    msg_lower = msg.lower()
    if "hello" in msg_lower or "hi" in msg_lower or "salam" in msg_lower:
        return f"Wa Alaikum Assalam! How can I assist you today?"
    if "time" in msg_lower:
        return f"Current time is {time.strftime('%I:%M %p')}."
    if "date" in msg_lower or "today" in msg_lower:
        return f"Today is {time.strftime('%A, %d %B %Y')}."
    if "thank" in msg_lower:
        return "You're welcome! Happy to help."
    if "bye" in msg_lower or "allah hafiz" in msg_lower:
        return "Allah Hafiz! Take care."
    return f"Thanks for your message! I'm your AI Employee. I'll get back to you shortly."

def email_reply(subject, body, from_addr):
    for skip in SKIP_DOMS:
        if skip in from_addr.lower():
            return None
    body_lower = body.lower()
    if "meeting" in body_lower or "appointment" in body_lower:
        return "Thank you for the meeting request. I have noted it and will confirm shortly."
    if "invoice" in body_lower or "payment" in body_lower:
        return "Thank you for your payment-related message. Our accounts team will review it."
    if "question" in body_lower or "help" in body_lower or "support" in body_lower:
        return f"Thank you for reaching out regarding '{subject}'. I'll look into this and get back to you within 24 hours."
    return f"Thank you for your email regarding '{subject}'. I have received it and will respond soon."

# === WhatsApp Worker ===

async def whatsapp_worker():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    ctx = await p.chromium.launch_persistent_context(
        user_data_dir=PROFILE, headless=False,
        channel="chrome",
        args=["--window-size=500,600", "--window-position=1400,50"],
        viewport={"width": 480, "height": 580},
    )
    page = ctx.pages[0] if ctx.pages else await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)
    await asyncio.sleep(10)

    if not await page.query_selector('[data-testid="chat-list"]'):
        print("[WhatsApp] Not logged in. Run wa_qr_connect.py first.")
        await ctx.close(); await p.stop(); return

    print("[WhatsApp] Monitoring for messages...")
    seen = set()
    try:
        while True:
            chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
            for c in chats:
                text = await c.inner_text()
                if text not in seen:
                    lines = text.strip().split("\n")
                    name = lines[0] if lines else "?"
                    msg = lines[-1] if len(lines) > 1 else ""
                    skip = ["loading", "unread message", "photo", "video", "document", "deleted this message", "pinned a message"]
                    if any(k in msg.lower() for k in skip):
                        seen.add(text)
                        continue
                    if msg.strip() in [".", "?", "..", "...", "1", "2", "3", "4", "5"]:
                        seen.add(text)
                        continue
                    if len(msg.strip()) <= 1:
                        seen.add(text)
                        continue
                    if "I'm your AI Employee" in msg or "AI assistant" in msg or "get back to you" in msg:
                        seen.add(text)
                        continue
                    print(f"[WA] {name}: {msg[:80]}")

                    draft = ai_reply(name, msg)
                    save_draft("whatsapp", name, "", msg, draft)
                    print(f"[WA] Draft ready for {name}")
                    seen.add(text)
            await asyncio.sleep(3)
    except: pass
    finally:
        await ctx.close(); await p.stop()

# === Gmail Worker ===

def gmail_worker():
    sys.path.insert(0, BASE)
    from auth import get_gmail_service
    service = get_gmail_service()
    print(f"[Gmail] Monitoring {GMAIL}...")
    seen = set()
    try:
        while True:
            results = service.users().messages().list(userId="me", labelIds=["INBOX", "UNREAD"], maxResults=5).execute()
            for msg in results.get("messages", []):
                if msg["id"] in seen: continue
                data = service.users().messages().get(userId="me", id=msg["id"], format="metadata").execute()
                headers = data.get("payload", {}).get("headers", [])
                subject = next((h["value"] for h in headers if h["name"] == "Subject"), "")
                from_ = next((h["value"] for h in headers if h["name"] == "From"), "")
                print(f"[Gmail] {from_}: {subject}")

                draft = email_reply(subject, "", from_)
                if draft:
                    save_draft("gmail", from_, subject, subject, draft)
                    print(f"[Gmail] Draft saved for {from_}")
                else:
                    print(f"[Gmail] Skipped (system email)")
                seen.add(msg["id"])
            time.sleep(30)
    except: pass

# === Drafts Viewer ===

def show_drafts():
    files = sorted(os.listdir(DRAFTS_DIR))
    if not files:
        print("No drafts found.")
        return
    for f in files:
        if not f.endswith(".json"): continue
        with open(os.path.join(DRAFTS_DIR, f), "r", encoding="utf-8") as fp:
            d = json.load(fp)
        print(f"\n{'='*50}")
        print(f"File: {f}")
        print(f"Platform: {d['platform']}")
        print(f"From: {d['sender']}")
        print(f"Subject: {d['subject']}")
        print(f"Original: {d['original'][:100]}")
        print(f"Draft: {d['draft']}")
        print(f"Status: {d['status']}")

# === Main ===

def main():
    print("=" * 45)
    print("  AI EMPLOYEE - Draft Mode")
    print(f"  Gmail: {GMAIL}")
    print("  WhatsApp: Active")
    print("  Drafts: {DRAFTS_DIR}")
    print("=" * 45)
    print("  AI sirf DRAFT banay ga - auto-send nahi kare ga")
    print("  Drafts check karne ke liye: drafts/ folder dekhein")
    print("  Ya: python ai_employee.py --show-drafts")
    print("=" * 45)

    t = threading.Thread(target=gmail_worker, daemon=True)
    t.start()

    asyncio.run(whatsapp_worker())

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--show-drafts":
        show_drafts()
    else:
        main()
