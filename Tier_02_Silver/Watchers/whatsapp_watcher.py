import os
import sys
import asyncio

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
STATE_FILE = os.path.join(os.path.dirname(__file__), "..", "..", "whatsapp_state.json")


class WhatsAppWatcher:
    def __init__(self, vault_path):
        self.vault_path = vault_path
        self._running = False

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

    def start(self):
        self._running = True
        import threading
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        print("WhatsAppWatcher started")

    def stop(self):
        self._running = False

    def _run(self):
        import asyncio
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        p, b, ctx, page = loop.run_until_complete(self._start())
        if not page:
            return
        loop.run_until_complete(self._poll(page, b, p))

    async def _poll(self, page, browser, playwright):
        seen = set()
        while self._running:
            try:
                chats = await page.query_selector_all('[data-testid="cell-frame-container"]')
                for c in chats:
                    text = await c.inner_text()
                    if text not in seen:
                        lines = text.strip().split("\n")
                        name = lines[0] if lines else "?"
                        msg = lines[-1] if len(lines) > 1 else ""
                        print(f"\n💬 [Silver WhatsApp] {name}: {msg}")
                        seen.add(text)
                await asyncio.sleep(5)
            except:
                await asyncio.sleep(10)
        await browser.close()
        await playwright.stop()
