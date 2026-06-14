import sys, os, asyncio

STATE = os.path.join(os.path.dirname(__file__), "whatsapp_state.json")
print(f"Session: {os.path.getsize(STATE)} bytes" if os.path.exists(STATE) else "No session")

async def test():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    
    # Use channel="chrome" instead of executable_path
    b = await p.chromium.launch(headless=False, channel="chrome")
    ctx = await b.new_context(
        storage_state=STATE if os.path.exists(STATE) else None,
        viewport={"width": 1000, "height": 700},
    )
    page = await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=30000)
    await asyncio.sleep(5)

    has = await page.query_selector('[data-testid="chat-list"]')
    print(f"Chat list: {has is not None}")
    
    if has:
        print("CONNECTED! Monitoring...")
        seen = set()
        try:
            while True:
                chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
                for c in chats:
                    text = await c.inner_text()
                    if text not in seen:
                        lines = text.strip().split("\n")
                        print(f"\n[MSG] {lines[0]}: {lines[-1][:100]}")
                        seen.add(text)
                await asyncio.sleep(3)
        except: pass
    else:
        # Not logged in - check for QR
        qr = await page.query_selector("canvas")
        print(f"Canvas (QR): {qr is not None}")
        body = await page.inner_text("body")
        print(f"Body: {body[:200]}")
        
        if qr:
            print("\nQR visible - scan with phone!")
            try:
                await page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)
                print("CONNECTED!")
                await ctx.storage_state(path=STATE)
                print(f"Session saved: {STATE}")
            except:
                print("Timeout")
    
    await b.close()
    await p.stop()

asyncio.run(test())
