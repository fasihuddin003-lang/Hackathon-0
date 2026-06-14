import sys, os, asyncio, platform

STATE = os.path.join("..", "whatsapp_state.json")
CHROME_PATH = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
if not os.path.exists(CHROME_PATH):
    CHROME_PATH = os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\Application\\chrome.exe")
if not os.path.exists(CHROME_PATH):
    # Try finding Chrome via registry
    import winreg
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe")
        CHROME_PATH = winreg.QueryValue(key, None)
        winreg.CloseKey(key)
    except:
        pass

print(f"Using Chrome: {CHROME_PATH}")
print(f"Session exists: {os.path.exists(STATE)}")

async def test():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    
    if os.path.exists(CHROME_PATH):
        b = await p.chromium.launch(
            headless=False,
            executable_path=CHROME_PATH,
            args=["--no-sandbox"],
        )
    else:
        b = await p.chromium.launch(
            headless=False,
            channel="chrome",
            args=["--no-sandbox"],
        )
    
    ctx = await b.new_context(
        storage_state=STATE if os.path.exists(STATE) else None,
        viewport={"width": 1280, "height": 720},
    )
    page = await ctx.new_page()
    print("Loading web.whatsapp.com with Chrome...")
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)
    await asyncio.sleep(5)

    body = await page.inner_text("body")
    if "update" in body.lower() and "chrome" in body.lower():
        print("Still blocked. Trying Firefox...")
        await b.close()
        b = await p.firefox.launch(headless=False)
        ctx = await b.new_context(
            storage_state=STATE if os.path.exists(STATE) else None,
            viewport={"width": 1280, "height": 720},
        )
        page = await ctx.new_page()
        await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)
        await asyncio.sleep(5)
        body = await page.inner_text("body")

    has_chat = await page.query_selector('[data-testid="chat-list"]')
    print(f"Chat list: {has_chat is not None}")
    
    if has_chat:
        print("CONNECTED! Monitoring...")
        seen = set()
        try:
            while True:
                chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
                for c in chats:
                    text = await c.inner_text()
                    if text not in seen:
                        print(f"\n[MSG] {text[:200]}")
                        seen.add(text)
                await asyncio.sleep(3)
        except:
            pass
    else:
        print(f"\nPage says: {body[:300]}")
        print("\nSession expired or QR needed.")
        input("\nPress Enter to exit...")

    await b.close()
    await p.stop()

asyncio.run(test())
