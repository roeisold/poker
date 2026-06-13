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

        # Clear localStorage to ensure a clean state
        page.evaluate("localStorage.clear()")
        page.reload()

        # By default there are 2 players.
        # Fill the first player with an XSS payload
        payload = "<img src=x onerror=window.xss_triggered=true>"
        page.locator(".friend-entry").nth(0).locator(".friend-name").fill(payload)
        page.locator(".friend-entry").nth(0).locator(".buy-in").fill("10")

        # Fill the second player
        page.locator(".friend-entry").nth(1).locator(".friend-name").fill("Bob")
        page.locator(".friend-entry").nth(1).locator(".buy-in").fill("0")
        page.locator(".friend-entry").nth(1).locator(".white-count").fill("100") # 100 * 0.25 = 25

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
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
