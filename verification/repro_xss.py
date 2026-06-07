from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Navigate to the app
        try:
            page.goto("http://127.0.0.1:5000")
        except Exception as e:
            print(f"Error navigating to page: {e}")
            return

        # Fill first player (already exists)
        # Using a payload that will definitely trigger if not escaped
        payload = "<img src=x onerror='window.xss_triggered=true'>"

        # Wait for the first player entry
        page.wait_for_selector(".friend-entry:nth-child(1)")

        page.fill(".friend-entry:nth-child(1) .friend-name", payload)
        page.fill(".friend-entry:nth-child(1) .buy-in", "10")

        # Fill second player (already exists)
        page.fill(".friend-entry:nth-child(2) .friend-name", "Bob")
        page.fill(".friend-entry:nth-child(2) .buy-in", "0")
        page.fill(".friend-entry:nth-child(2) .white-count", "100")

        # Click calculate
        page.click("button[type='submit']")

        # Wait for results
        try:
            page.wait_for_selector("#resultsCard", state="visible", timeout=5000)
        except:
            print("Results card did not appear")

        # Check if XSS was triggered
        xss_triggered = page.evaluate("window.xss_triggered")
        print(f"XSS Triggered: {xss_triggered}")

        page.screenshot(path="verification/xss_repro.png")
        browser.close()

if __name__ == "__main__":
    # Kill any existing process on port 5000
    subprocess.run("kill $(lsof -t -i :5000) 2>/dev/null || true", shell=True)
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
