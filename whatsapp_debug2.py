import sys, os, asyncio

STATE = os.path.join("..", "whatsapp_state.json")
print(f"Session exists: {os.path.exists(STATE)}, size: {os.path.getsize(STATE)}")

async def test():
    from playwright.async_api import async_playwright
    p = await async_playwright().start()
    b = await p.chromium.launch(headless=True)
    ctx = await b.new_context(
        storage_state=STATE if os.path.exists(STATE) else None,
        viewport={"width": 1280, "height": 720},
    )
    page = await ctx.new_page()
    print("Loading...")
    await page.goto("https://web.whatsapp.com", wait_until="load", timeout=45000)
    await asyncio.sleep(8)

    body = await page.inner_text("body")
    print(f"\n=== PAGE BODY (first 1000 chars) ===\n{body[:1000]}\n===")

    await page.screenshot(path="debug_screenshot.png")
    print("\nScreenshot saved to debug_screenshot.png")

    print(f"\nURL: {page.url}")
    print(f"Title: {await page.title()}")

    await b.close()
    await p.stop()

asyncio.run(test())
