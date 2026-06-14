import os, asyncio

PROFILE = os.path.join(os.path.dirname(__file__), "whatsapp_profile")

async def main():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    ctx = await p.chromium.launch_persistent_context(
        user_data_dir=PROFILE,
        headless=False,
        channel="chrome",
        args=["--window-size=550,650", "--window-position=200,100"],
        viewport={"width": 500, "height": 600},
    )
    page = ctx.pages[0] if ctx.pages else await ctx.new_page()
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=60000)

    has = await page.query_selector('[data-testid="chat-list"]')
    if has:
        print("Already logged in!")
        await ctx.close(); await p.stop(); return

    print("\n" + "=" * 50)
    print("WHATSAPP QR CODE - SCAN KAREIN")
    print("=" * 50)
    print("Phone mein WhatsApp kholen -> Linked Devices -> Link a Device")
    print("QR code scan karein.")
    print("=" * 50)

    try:
        await page.wait_for_selector('[data-testid="chat-list"]', timeout=120000)
        print("\nWhatsApp Connected!")
        await page.wait_for_timeout(3000)
    except:
        print("\nNot connected within 2 minutes. Try again.")

    await ctx.close(); await p.stop()

asyncio.run(main())
