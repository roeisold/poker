from playwright.sync_api import sync_playwright
import os
import time
import subprocess
import socket

def wait_for_port(port, timeout=10):
    start_time = time.time()
    while time.time() - start_time < timeout:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            if sock.connect_ex(('127.0.0.1', port)) == 0:
                return True
        time.sleep(0.1)
    return False

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            page.goto("http://127.0.0.1:5000")
        except Exception as e:
            print(f"Error navigating to page: {e}")
            return

        payload = "<img src=x onerror=window.xss_triggered=true>"
        page.locator(".friend-entry").nth(0).locator(".friend-name").fill(payload)
        page.locator(".friend-entry").nth(0).locator(".buy-in").fill("10")

        page.locator(".friend-entry").nth(1).locator(".friend-name").fill("Bob")
        page.locator(".friend-entry").nth(1).locator(".buy-in").fill("0")
        page.locator(".friend-entry").nth(1).locator(".white-count").fill("100")

        page.click("button[type='submit']")

        try:
            page.wait_for_selector("#resultsCard", state="visible", timeout=5000)
        except Exception:
            print("Results card did not appear")

        xss_triggered = page.evaluate("window.xss_triggered")
        print(f"XSS Triggered: {xss_triggered}")

        browser.close()

if __name__ == "__main__":
    process = subprocess.Popen(["python3", "app.py"])
    if wait_for_port(5000):
        try:
            run_test()
        finally:
            process.kill()
    else:
        print("Server failed to start")
        process.kill()
