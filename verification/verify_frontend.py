from playwright.sync_api import sync_playwright
import subprocess
import time
import os

def run_cuj(page):
    page.goto("http://127.0.0.1:5000")
    page.wait_for_timeout(1000)

    # 1. Show existing players (XSS safe now)
    # We already tested XSS with repro_xss.py, here we show the UI
    page.locator(".friend-entry:nth-child(1) .friend-name").fill("Alice")
    page.wait_for_timeout(500)
    page.locator(".friend-entry:nth-child(1) .buy-in").fill("20")
    page.wait_for_timeout(500)

    page.locator(".friend-entry:nth-child(2) .friend-name").fill("Bob")
    page.wait_for_timeout(500)
    page.locator(".friend-entry:nth-child(2) .buy-in").fill("10")
    page.wait_for_timeout(500)
    # Give Bob some chips
    page.locator(".friend-entry:nth-child(2) .white-count").fill("120") # 120 * 0.25 = 30
    page.wait_for_timeout(500)

    # 2. Calculate
    page.get_by_role("button", name="Calculate Debts").click()
    page.wait_for_timeout(1000)

    # Take screenshot of results
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                record_video_dir="/home/jules/verification/videos"
            )
            page = context.new_page()
            try:
                run_cuj(page)
            finally:
                context.close()
                browser.close()
    finally:
        process.kill()
