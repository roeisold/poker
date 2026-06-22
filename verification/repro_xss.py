from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Grant clipboard permissions just in case, though not needed for this test
        context = browser.new_context(permissions=['clipboard-read', 'clipboard-write'])
        page = context.new_page()

        # Navigate to the app
        try:
            page.goto("http://127.0.0.1:5000")
            # Clear localStorage to start fresh
            page.evaluate("localStorage.clear()")
            page.reload()
        except Exception as e:
            print(f"Error navigating to page: {e}")
            browser.close()
            return

        # We should have 2 players by default
        # Add a player with an XSS payload in the name
        payload = "<img src=x onerror=window.xss_triggered=true>"

        # Fill first player
        page.fill(".friend-entry:nth-child(1) .friend-name", payload)
        page.fill(".friend-entry:nth-child(1) .buy-in", "10")

        # Fill second player
        page.fill(".friend-entry:nth-child(2) .friend-name", "Bob")
        page.fill(".friend-entry:nth-child(2) .buy-in", "0")
        page.fill(".friend-entry:nth-child(2) .white-count", "100") # 100 * 0.25 = 25

        # Click calculate
        page.click("button[type='submit']")

        # Wait for results to be populated
        try:
            page.wait_for_selector("#resultsCard", state="visible", timeout=5000)
        except Exception:
            print("Timed out waiting for #resultsCard. Checking if XSS was triggered anyway.")

        # Check if XSS was triggered
        xss_triggered = page.evaluate("window.xss_triggered === true")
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
