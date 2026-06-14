import asyncio
from playwright.async_api import async_playwright
import os

OUTPUT_PATH = "../../Obsidian_Vault/Logs/browser_screenshot.png"

async def open_website(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(url)
        await page.screenshot(path=OUTPUT_PATH)
        await browser.close()
        return f"Screenshot saved at {OUTPUT_PATH}"

if __name__ == "__main__":
    url_to_test = "https://example.com"
    asyncio.run(open_website(url_to_test))
