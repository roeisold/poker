from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Start the app
        process = subprocess.Popen(["python3", "app.py"])
        time.sleep(3)

        try:
            # Navigate to the app
            page.goto("http://127.0.0.1:5000")

            # Clear localStorage to ensure a clean state
            page.evaluate("localStorage.clear()")
            page.reload()

            # Add a player with an XSS payload in the name
            payload = "<img src=x onerror=window.xss_triggered=true>"
            page.fill(".friend-entry:nth-child(1) .friend-name", payload)
            page.fill(".friend-entry:nth-child(1) .buy-in", "10")

            # Fill in Bob's name
            page.fill(".friend-entry:nth-child(2) .friend-name", "Bob")
            page.fill(".friend-entry:nth-child(2) .buy-in", "0")

            # Give Bob some chips
            page.fill(".friend-entry:nth-child(2) .white-count", "100") # 100 * 0.25 = 25

            # Click calculate
            page.click("button[type='submit']")

            # Wait for results to be populated
            page.wait_for_selector("#resultsCard", state="visible", timeout=10000)

            # Check if XSS was triggered
            xss_triggered = page.evaluate("window.xss_triggered")
            print(f"XSS Triggered: {bool(xss_triggered)}")

            page.screenshot(path="verification/xss_repro_debug.png")
        except Exception as e:
            print(f"Error during test: {e}")
            page.screenshot(path="verification/xss_error.png")
        finally:
            process.kill()
            browser.close()

if __name__ == "__main__":
    run_test()
