from playwright.sync_api import sync_playwright

class BrowserActions:
    def __init__(self):
        self.playwright = None
        self.browser = None

    def launch(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch()

    def navigate(self, url):
        page = self.browser.new_page()
        page.goto(url)
        return page.title()

    def close(self):
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
