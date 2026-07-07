import multiprocessing
import time
import pytest
from playwright.sync_api import sync_playwright
from app import app
import os

def run_server():
    app.run(port=5001, debug=False)

@pytest.fixture(scope="module")
def server():
    p = multiprocessing.Process(target=run_server)
    p.start()
    time.sleep(2)
    yield
    p.terminate()

def test_copy_feature(server):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        # Grant clipboard permissions
        context = browser.new_context(permissions=['clipboard-read', 'clipboard-write'])
        page = context.new_page()
        page.goto("http://localhost:5001")

        # Add player data
        page.fill("input.friend-name >> nth=0", "Alice")
        page.fill("input.buy-in >> nth=0", "100")
        page.fill("input.white-count >> nth=0", "0") # Alice has 0 chips, owes 100

        page.fill("input.friend-name >> nth=1", "Bob")
        page.fill("input.buy-in >> nth=1", "0")
        page.fill("input.white-count >> nth=1", "400") # Bob has 100 chips (400 * 0.25), is owed 100

        # Calculate
        page.click("button[type='submit']")

        # Wait for results
        page.wait_for_selector("#resultsCard", state="visible")

        # Check if Copy Plan button is visible
        copy_btn = page.locator("#copyBtn")
        assert copy_btn.is_visible()

        # Click Copy Plan
        copy_btn.click()

        # Verify visual feedback
        page.wait_for_function("() => document.getElementById('copyBtn').innerText.includes('Copied')")
        assert "btn-outline-success" in copy_btn.get_attribute("class")

        # Verify clipboard content
        # Note: reading from clipboard in headless playwright can be tricky,
        # but since we granted permissions it should work.
        clipboard_content = page.evaluate("navigator.clipboard.readText()")
        assert "Alice pays Bob: $100.00" in clipboard_content
        assert "Settlement Plan:" in clipboard_content

        browser.close()

if __name__ == "__main__":
    # If run directly, just run the test logic
    pytest.main([__file__])
