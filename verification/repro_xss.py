from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.on("console", lambda msg: print(f"BROWSER CONSOLE: {msg.text}"))
        page.on("pageerror", lambda err: print(f"BROWSER ERROR: {err.message}"))

        # Navigate to the app
        try:
            page.goto("http://127.0.0.1:5000")
            # Clear localStorage to start fresh
            page.evaluate("localStorage.clear()")
            page.reload()
        except Exception as e:
            print(f"Error navigating to page: {e}")
            return

        # Wait for the default two players to be created
        page.wait_for_selector(".friend-entry:nth-child(2)")

        # Fill the first player with an XSS payload
        payload = "<img src=x onerror=window.xss_triggered=true>"
        page.fill(".friend-entry:nth-child(1) .friend-name", payload)
        page.fill(".friend-entry:nth-child(1) .buy-in", "10")

        # Fill the second player
        page.fill(".friend-entry:nth-child(2) .friend-name", "Bob")
        page.fill(".friend-entry:nth-child(2) .buy-in", "0")
        # Give Bob some chips so there is a settlement
        page.fill(".friend-entry:nth-child(2) .white-count", "100")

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
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
