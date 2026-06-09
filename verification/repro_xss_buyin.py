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

        # Set malicious localStorage
        # buyIn XSS payload
        payload = '"><img src=x onerror=window.xss_triggered=true>'
        page.evaluate("payload => { localStorage.setItem('playerData', JSON.stringify([{ 'name': 'Alice', 'buyIn': payload, 'chipCounts': {} }])); }", payload)

        # Reload to trigger the load from localStorage
        page.reload()

        # Check if XSS was triggered
        xss_triggered = page.evaluate("window.xss_triggered")
        print(f"XSS Triggered via buyIn: {xss_triggered}")

        page.screenshot(path="verification/xss_buyin_repro.png")
        browser.close()

if __name__ == "__main__":
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
