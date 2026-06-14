import os
import sys
import asyncio

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
STATE_FILE = os.path.join(os.path.dirname(__file__), "..", "..", "whatsapp_state.json")


class WhatsAppWatcher:
    def __init__(self, api_url=None, api_token=None, poll_interval=30):
        self.poll_interval = poll_interval

    async def _start(self):
        from playwright.async_api import async_playwright
        p = await async_playwright().start()
        b = await p.chromium.launch(headless=False)
        ctx = await b.new_context(
            storage_state=STATE_FILE if os.path.exists(STATE_FILE) else None,
            viewport={"width": 1000, "height": 700},
        )
        page = await ctx.new_page()
        await page.goto("https://web.whatsapp.com", wait_until="load", timeout=30000)
        try:
            await page.wait_for_selector('[data-testid="chat-list"]', timeout=15000)
            print("✅ WhatsApp Connected!")
            return p, b, ctx, page
        except:
            print("❌ Session expired")
            return None, None, None, None

    def watch(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        p, b, ctx, page = loop.run_until_complete(self._start())
        if not page:
            return
        loop.run_until_complete(self._poll(page, b, p))

    async def _poll(self, page, browser, playwright):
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
                        print(f"\n💬 [Platinum WhatsApp] {name}: {msg}")
                        seen.add(text)
                await asyncio.sleep(self.poll_interval)
        except KeyboardInterrupt:
            pass
        finally:
            await browser.close()
            await playwright.stop()
