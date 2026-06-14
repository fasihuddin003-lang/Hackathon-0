import asyncio
import os

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "Obsidian_Vault", "Logs")


class BrowserMCP:
    def screenshot(self, url, name="screenshot"):
        try:
            from playwright.async_api import async_playwright
            path = os.path.join(OUTPUT_PATH, f"{name}.png")

            async def _shot():
                async with async_playwright() as p:
                    browser = await p.chromium.launch()
                    page = await browser.new_page()
                    await page.goto(url)
                    await page.screenshot(path=path)
                    await browser.close()

            asyncio.run(_shot())
            return f"Silver: Screenshot saved - {path}"
        except ImportError:
            return f"Silver: Screenshot of {url} (playwright not installed)"
