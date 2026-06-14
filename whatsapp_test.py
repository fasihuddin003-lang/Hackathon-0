import os, asyncio

STATE = os.path.join("..", "whatsapp_state.json")
print(f"Session exists: {os.path.exists(STATE)}")

async def test():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    b = await p.chromium.launch(headless=False)
    ctx = await b.new_context(
        storage_state=STATE if os.path.exists(STATE) else None,
        viewport={"width": 1000, "height": 700},
    )
    page = await ctx.new_page()
    print("Loading web.whatsapp.com...")
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=45000)
    print("Page loaded. Checking session...")
    await asyncio.sleep(5)

    has_chat = await page.query_selector('[data-testid="chat-list"]')
    print(f"Chat list found: {has_chat is not None}")

    if has_chat:
        print("SESSION WORKING!")
        seen = set()
        print("Monitoring messages... (Ctrl+C to stop)")
        try:
            while True:
                chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
                for c in chats:
                    text = await c.inner_text()
                    if text not in seen:
                        print(f"[MSG] {text[:200]}")
                        seen.add(text)
                await asyncio.sleep(3)
        except Exception:
            pass
    else:
        qr = await page.evaluate(
            '() => { const el = document.querySelector("[data-ref]"); return el ? el.getAttribute("data-ref") : null }'
        )
        canvas = await page.query_selector("canvas")
        print(f"QR data-ref: {qr}")
        print(f"Canvas found: {canvas is not None}")
        print("Session expired or QR needed. Run connect again.")
        input("Press Enter to exit...")

    await b.close()
    await p.stop()

asyncio.run(test())
