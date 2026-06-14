import sys, os, asyncio

STATE = os.path.join(os.path.dirname(__file__), "whatsapp_state.json")
CHROME_PATH = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

print(f"Session: {STATE}")
print(f"Exists: {os.path.exists(STATE)}")

async def main():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    
    b = await p.chromium.launch(
        headless=False,
        executable_path=CHROME_PATH,
        args=["--no-sandbox"],
    )
    
    ctx = await b.new_context(
        storage_state=STATE if os.path.exists(STATE) else None,
        viewport={"width": 1100, "height": 750},
    )
    page = await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)

    # Check if already in
    try:
        await page.wait_for_selector('[data-testid="chat-list"]', timeout=5000)
        print("Already logged in!")
        await ctx.storage_state(path=STATE)
        print("Session refreshed.")
        await b.close()
        await p.stop()
        return
    except:
        pass

    print("\n" + "=" * 50)
    print("QR CODE SCREEN OPEN IN CHROME")
    print("Phone: WhatsApp → Linked Devices → Link a Device")
    print("=" * 50)

    try:
        await page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)
        print("\n✅ WhatsApp Connected!")
        await ctx.storage_state(path=STATE)
        print(f"Session saved: {STATE}")
    except:
        print("\n❌ Not connected within 2 minutes. Try again.")

    await b.close()
    await p.stop()

asyncio.run(main())
