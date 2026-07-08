from playwright.sync_api import sync_playwright
import os
import time
import subprocess
import json

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Grant clipboard permissions just in case, though not needed for this
        context = browser.new_context()
        page = context.new_page()

        # 1. Test XSS in index.html via buyIn
        page.goto("http://127.0.0.1:5000")

        # Inject malicious payload into localStorage
        payload = '1" onfocus="window.xss_triggered_buyin=true" autofocus="'
        player_data = [{"name": "Attacker", "buyIn": payload, "chipCounts": {}}]
        page.evaluate(f"localStorage.setItem('playerData', JSON.stringify({json.dumps(player_data)}))")

        # Reload to trigger
        page.reload()

        # Check if XSS was triggered
        time.sleep(1)
        xss_triggered_buyin = page.evaluate("window.xss_triggered_buyin || false")
        print(f"XSS Triggered via buyIn: {xss_triggered_buyin}")

        # 2. Test XSS in chip_setup.html via chipValues
        page.goto("http://127.0.0.1:5000/chip-setup")

        payload_chip = '1" onfocus="window.xss_triggered_chip=true" autofocus="'
        chip_values = {"white": payload_chip}
        page.evaluate(f"localStorage.setItem('chipValues', JSON.stringify({json.dumps(chip_values)}))")

        # Reload to trigger
        page.reload()

        # Check if XSS was triggered
        time.sleep(1)
        xss_triggered_chip = page.evaluate("window.xss_triggered_chip || false")
        print(f"XSS Triggered via chipValues: {xss_triggered_chip}")

        browser.close()

if __name__ == "__main__":
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
