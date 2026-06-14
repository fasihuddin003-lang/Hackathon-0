import os
import sys
import time
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
STATE_FILE = os.path.join(os.path.dirname(__file__), "..", "..", "whatsapp_selenium.json")
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "whatsapp_profile")


class WhatsAppWatcher:
    def __init__(self, vault_path=None):
        self.vault_path = vault_path or os.path.join(os.path.dirname(__file__), "..", "Obsidian_Vault")
        self._running = False
        self._driver = None

    def connect(self):
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from webdriver_manager.chrome import ChromeDriverManager

        opts = Options()
        opts.add_argument(f"--user-data-dir={DATA_DIR}")
        opts.add_argument("--profile-directory=WhatsAppAI")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")

        # Use existing session if profile exists
        profile_prefs = os.path.join(DATA_DIR, "WhatsAppAI", "Preferences")
        has_session = os.path.exists(profile_prefs)
        if has_session:
            print("WhatsApp: Session profile found. Attempting reconnect...")

        service = Service(ChromeDriverManager().install())
        self._driver = webdriver.Chrome(service=service, options=opts)
        self._driver.get("https://web.whatsapp.com")
        print("Loading WhatsApp Web...")

        # Debug: take screenshot
        import time
        time.sleep(5)
        ss_path = os.path.join(os.path.dirname(__file__), "..", "..", "wa_debug.png")
        self._driver.save_screenshot(ss_path)
        print(f"Screenshot saved: {ss_path}")
        print(f"Page title: {self._driver.title}")
        print(f"Page URL: {self._driver.current_url}")

        body = self._driver.find_element(By.TAG_NAME, "body").text[:300]
        print(f"Body text: {body}")

        # Wait for login
        try:
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.common.by import By

            wait = WebDriverWait(self._driver, 60 if has_session else 120)
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="chat-list"]')))
            print("✅ WhatsApp Connected!")
            return True
        except:
            print("❌ Not connected. QR may be needed.")
            return False

    def watch(self):
        if not self._driver:
            ok = self.connect()
            if not ok:
                return

        from selenium.webdriver.common.by import By
        from selenium.common.exceptions import StaleElementReferenceException

        print("📡 Monitoring messages... (Ctrl+C to stop)")
        seen = set()
        try:
            while True:
                try:
                    chats = self._driver.find_elements(By.CSS_SELECTOR, '[data-testid="cell-frame-container"]')
                    for c in chats:
                        text = c.text.strip()
                        if text and text not in seen:
                            lines = text.split("\n")
                            name = lines[0] if lines else "?"
                            msg = lines[-1] if len(lines) > 1 else ""
                            print(f"\n💬 [{name}] {msg[:150]}")
                            seen.add(text)
                except StaleElementReferenceException:
                    pass
                time.sleep(5)
        except KeyboardInterrupt:
            pass
        finally:
            if self._driver:
                self._driver.quit()


if __name__ == "__main__":
    w = WhatsAppWatcher()
    w.watch()
