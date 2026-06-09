from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to the app
        try:
            page.goto("http://127.0.0.1:5000")
        except Exception as e:
            print(f"Error navigating to page: {e}")
            return

        # Clear any existing data
        page.evaluate("localStorage.clear()")
        page.reload()

        # Use existing two players and fill them
        payload = "<img src=x onerror=window.xss_triggered=true>"

        # Player 1
        page.wait_for_selector(".friend-entry:nth-child(1)")
        page.fill(".friend-entry:nth-child(1) .friend-name", payload)
        page.fill(".friend-entry:nth-child(1) .buy-in", "10")

        # Player 2
        page.wait_for_selector(".friend-entry:nth-child(2)")
        page.fill(".friend-entry:nth-child(2) .friend-name", "Bob")
        page.fill(".friend-entry:nth-child(2) .buy-in", "0")
        page.fill(".friend-entry:nth-child(2) .white-count", "100") # 100 * 0.25 = 25

        # Click calculate
        page.click("button[type='submit']")

        # Wait for results to be populated
        page.wait_for_selector("#resultsCard", state="visible")

        # Check if XSS was triggered
        xss_triggered = page.evaluate("window.xss_triggered")
        print(f"XSS Triggered: {xss_triggered}")

        page.screenshot(path="verification/xss_repro.png")
        browser.close()

if __name__ == "__main__":
    # Ensure app is running
    # The previous run_in_bash_session might have failed to keep it running
    # or it might still be running. Let's try to start it and wait.
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
