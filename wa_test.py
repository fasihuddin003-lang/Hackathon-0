import sys, os, asyncio

STATE = os.path.join(os.path.dirname(__file__), "whatsapp_state.json")
CHROME = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

print(f"Session: {os.path.getsize(STATE)} bytes")

async def test():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    b = await p.chromium.launch(headless=False, executable_path=CHROME)
    ctx = await b.new_context(storage_state=STATE, viewport={"width": 1000, "height": 700})
    page = await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=30000)
    await asyncio.sleep(3)

    has = await page.query_selector('[data-testid="chat-list"]')
    print(f"Chat list: {has is not None}")

    if has:
        print("SESSION WORKING! Monitoring messages...")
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
                        print(f"\n[MSG] {name}: {msg[:100]}")
                        seen.add(text)
                await asyncio.sleep(3)
        except KeyboardInterrupt:
            pass
    else:
        body = await page.inner_text("body")
        print(f"Body: {body[:300]}")

    await b.close()
    await p.stop()

asyncio.run(test())
