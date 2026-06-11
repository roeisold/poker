from playwright.sync_api import sync_playwright
import os
import time
import subprocess

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Use a context to grant clipboard permissions if needed,
        # though not needed for this specific test
        context = browser.new_context()
        page = context.new_page()

        try:
            print("--- Testing XSS in index.html ---")
            page.goto("http://127.0.0.1:5000")

            # Test XSS in buyIn via localStorage
            payload = '0" onfocus="window.buyin_xss_triggered=true" autofocus="'
            page.evaluate(f"""() => {{
                localStorage.setItem('playerData', JSON.stringify([
                    {{
                        name: 'Attacker',
                        buyIn: '{payload}',
                        chipCounts: {{ white: '0' }}
                    }},
                    {{
                        name: 'Bob',
                        buyIn: '0',
                        chipCounts: {{ white: '0' }}
                    }}
                ]));
            }}""")
            page.reload()
            time.sleep(1)
            buyin_xss = page.evaluate("window.buyin_xss_triggered")
            print(f"Buy-in XSS Triggered: {bool(buyin_xss)}")

            # Test XSS in chipCount
            payload_chip = '0" onfocus="window.chip_xss_triggered=true" autofocus="'
            page.evaluate(f"""() => {{
                localStorage.setItem('playerData', JSON.stringify([
                    {{
                        name: 'Attacker',
                        buyIn: '0',
                        chipCounts: {{ white: '{payload_chip}' }}
                    }}
                ]));
            }}""")
            page.reload()
            time.sleep(1)
            chip_xss = page.evaluate("window.chip_xss_triggered")
            print(f"Chip Count XSS Triggered: {bool(chip_xss)}")

            print("\n--- Testing XSS in chip_setup.html ---")
            page.goto("http://127.0.0.1:5000/chip-setup")
            payload_val = '0" onfocus="window.setup_xss_triggered=true" autofocus="'
            page.evaluate(f"""() => {{
                localStorage.setItem('chipValues', JSON.stringify({{
                    white: '{payload_val}'
                }}));
                // Also need to set selectedChips to include white
                localStorage.setItem('selectedChips', JSON.stringify(['white']));
            }}""")
            page.reload()
            time.sleep(1)
            setup_xss = page.evaluate("window.setup_xss_triggered")
            print(f"Chip Setup XSS Triggered: {bool(setup_xss)}")

        except Exception as e:
            print(f"Error during test: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    # Kill any existing server
    subprocess.run("kill $(lsof -t -i :5000) 2>/dev/null || true", shell=True)
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        run_test()
    finally:
        process.kill()
