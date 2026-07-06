from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(permissions=['clipboard-read', 'clipboard-write'])
        page = context.new_page()

        # Navigate to the app
        try:
            page.goto("http://127.0.0.1:5000")
            page.evaluate("localStorage.clear()")
            page.reload()
        except Exception as e:
            print(f"Error navigating to page: {e}")
            return

        # Add a player with an XSS payload in the name
        payload = "<img src=x onerror=window.xss_triggered=true>"
        page.fill(".friend-entry:nth-child(1) .friend-name", payload)
        page.fill(".friend-entry:nth-child(1) .buy-in", "10")

        # Fill the second player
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

        # Check for Copy button
        copy_btn = page.locator("#copyBtn")
        print(f"Copy button visible: {copy_btn.is_visible()}")

        if copy_btn.is_visible():
            copy_btn.click()
            page.wait_for_function("document.getElementById('copyBtn').innerText.includes('Copied')")
            print("Copy feedback triggered")

        # Check header hierarchy
        h2_text = page.locator("h2").first.inner_text()
        print(f"H2 text: {h2_text}")

        page.screenshot(path="verification/verification_results.png", full_page=True)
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
