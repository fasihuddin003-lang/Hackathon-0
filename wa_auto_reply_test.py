import os, asyncio, sys

PROFILE = os.path.join(os.path.dirname(__file__), "whatsapp_profile")
AUTO_REPLY = "Hi! I'm an AI assistant. I'll get back to you soon."

def safe(text, n=100):
    return text.encode(sys.stdout.encoding or "utf-8", errors="replace").decode(sys.stdout.encoding or "utf-8")[:n]

async def test():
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
    print("Page loaded. Waiting for session...")
    await asyncio.sleep(10)

    has = await page.query_selector('[data-testid="chat-list"]')
    print(f"Chat list found: {has is not None}")
    if not has:
        body = await page.inner_text("body")
        print(f"Page body: {safe(body, 200)}")
        await ctx.close(); await p.stop(); return

    print("CONNECTED! Testing auto-reply...")
    print(f"Auto-reply: {AUTO_REPLY}")
    print("Monitoring...")
    seen = set()

    try:
        while True:
            chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
            for c in chats:
                text = await c.inner_text()
                if text not in seen:
                    lines = text.strip().split("\n")
                    name = safe(lines[0] if lines else "?")
                    msg = safe(lines[-1] if len(lines) > 1 else "")
                    print(f"\n[RECEIVED] {name}: {msg}")

                    await c.click()
                    await asyncio.sleep(1)

                    box = await page.query_selector('[data-testid="conversation-compose-box-input"]')
                    if box:
                        await box.fill(AUTO_REPLY)
                        await asyncio.sleep(0.5)
                        send_btn = await page.query_selector('[data-testid="compose-btn-send"]')
                        if send_btn:
                            await send_btn.click()
                        else:
                            await page.keyboard.press("Enter")
                        print(f"[SENT] Auto-reply to {name}")
                    seen.add(text)
            await asyncio.sleep(3)
    except KeyboardInterrupt:
        pass

    await ctx.close(); await p.stop()

asyncio.run(test())
