import asyncio
from playwright.async_api import async_playwright
import time

class LinkedInWatcher:
    def __init__(self, email, password, poll_interval=60):
        self.email = email
        self.password = password
        self.poll_interval = poll_interval
        self.browser = None
        self.page = None
        self.last_notifications_count = 0

    async def login(self):
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=True)
        self.page = await self.browser.new_page()
        await self.page.goto("https://www.linkedin.com/login")

        await self.page.fill('input[name="session_key"]', self.email)
        await self.page.fill('input[name="session_password"]', self.password)
        await self.page.click('button[type="submit"]')

        await self.page.wait_for_selector('#global-nav')
        print("Logged into LinkedIn successfully.")

    async def fetch_notifications_count(self):
        await self.page.goto("https://www.linkedin.com/feed/")
        try:
            count_element = await self.page.query_selector('span[data-test-global-nav-notifications-count]')
            if count_element:
                count_text = await count_element.inner_text()
                return int(count_text) if count_text.isdigit() else 0
            return 0
        except Exception as e:
            print(f"Error fetching notifications: {e}")
            return 0

    async def watch(self):
        await self.login()
        print("Starting LinkedIn watcher...")

        try:
            while True:
                count = await self.fetch_notifications_count()
                if count != self.last_notifications_count:
                    print(f"[LINKEDIN] New notifications: {count - self.last_notifications_count}")
                    self.last_notifications_count = count
                await asyncio.sleep(self.poll_interval)
        except KeyboardInterrupt:
            print("Stopping LinkedIn watcher...")
        finally:
            if self.browser:
                await self.browser.close()

if __name__ == "__main__":
    EMAIL = "your_email_here"
    PASSWORD = "your_password_here"

    watcher = LinkedInWatcher(email=EMAIL, password=PASSWORD, poll_interval=60)
    asyncio.run(watcher.watch())