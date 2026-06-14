import os, sys, asyncio
from dotenv import load_dotenv
from openai import OpenAI

ENV = os.path.join(os.path.dirname(__file__), "Tier_04_Platinum", "Config", ".env")
load_dotenv(ENV)

PROFILE = os.path.join(os.path.dirname(__file__), "whatsapp_profile")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def safe(text, n=150):
    return text.encode(sys.stdout.encoding or "utf-8", errors="replace").decode()[:n]

def ai_reply(name, msg):
    try:
        r = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant replying to WhatsApp messages. Reply concisely in the same language as the message. Keep it under 100 characters."},
                {"role": "user", "content": f"{name} says: {msg}"}
            ],
            temperature=0.7,
            max_tokens=150,
        )
        return r.choices[0].message.content.strip()
    except Exception as e:
        print(f"AI error: {e}")
        return "I'll get back to you shortly!"

async def main():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    ctx = await p.chromium.launch_persistent_context(
        user_data_dir=PROFILE,
        headless=False,
        args=["--window-size=600,700", "--window-position=100,50"],
        viewport={"width": 550, "height": 650},
    )
    page = ctx.pages[0] if ctx.pages else await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)
    await asyncio.sleep(10)

    if not await page.query_selector('[data-testid="chat-list"]'):
        print("Not logged in. Run wa_qr_connect.py first.")
        await ctx.close(); await p.stop(); return

    print("AI AUTO-REPLY ACTIVE (OpenAI GPT-4)")
    print("Monitoring messages...")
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
                    print(f"\n[RECEIVED] {safe(name)}: {safe(msg)}")

                    reply = ai_reply(name, msg)
                    print(f"[AI] Generating reply...")

                    await c.click()
                    await asyncio.sleep(1)

                    box = await page.query_selector('[data-testid="conversation-compose-box-input"]')
                    if box:
                        await box.fill(reply)
                        await asyncio.sleep(0.5)
                        send_btn = await page.query_selector('[data-testid="compose-btn-send"]')
                        if send_btn:
                            await send_btn.click()
                        else:
                            await page.keyboard.press("Enter")
                        print(f"[SENT] {safe(reply)}")
                    seen.add(text)
            await asyncio.sleep(3)
    except KeyboardInterrupt:
        pass

    await ctx.close(); await p.stop()

asyncio.run(main())
