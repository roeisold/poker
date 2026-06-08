import requests
import subprocess
import time
import os

def test_security_headers():
    print("Testing security headers...")
    try:
        response = requests.get("http://127.0.0.1:5000/")
        headers = response.headers

        expected_headers = {
            'Content-Security-Policy': "default-src 'self'; script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; style-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; img-src 'self' data:;",
            'X-Content-Type-Options': 'nosniff',
            'X-Frame-Options': 'DENY',
            'Referrer-Policy': 'strict-origin-when-cross-origin'
        }

        for header, expected_value in expected_headers.items():
            actual_value = headers.get(header)
            if actual_value == expected_value:
                print(f"  [PASS] {header}")
            else:
                print(f"  [FAIL] {header}: Expected '{expected_value}', got '{actual_value}'")
    except Exception as e:
        print(f"  [ERROR] Could not connect to server: {e}")

def test_input_validation():
    print("\nTesting input validation...")

    # Test with too many players
    print("Testing player limit (DoS mitigation)...")
    large_payload = {
        "friends": [["Player " + str(i), 0] for i in range(101)],
        "buy_ins": {},
        "chip_counts": {},
        "chip_values": {},
        "selected_chips": []
    }
    try:
        response = requests.post("http://127.0.0.1:5000/calculate", json=large_payload)
        if response.status_code == 400 and "too many players" in response.json().get("error", "").lower():
            print("  [PASS] Correctly rejected too many players")
        else:
            print(f"  [FAIL] Did not reject 101 players correctly. Status: {response.status_code}, Response: {response.text}")
    except Exception as e:
        print(f"  [ERROR] {e}")

    # Test with invalid friend format
    print("Testing invalid friend format...")
    invalid_payload = {
        "friends": ["Not a list of lists"],
        "buy_ins": {},
        "chip_counts": {},
        "chip_values": {},
        "selected_chips": []
    }
    try:
        response = requests.post("http://127.0.0.1:5000/calculate", json=invalid_payload)
        if response.status_code == 400:
            print("  [PASS] Correctly rejected invalid friend format")
        else:
            print(f"  [FAIL] Did not reject invalid friend format. Status: {response.status_code}")
    except Exception as e:
        print(f"  [ERROR] {e}")

if __name__ == "__main__":
    # Install requests if not present
    # subprocess.run(["pip", "install", "requests"], check=True)

    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(2)
    try:
        test_security_headers()
        test_input_validation()
    finally:
        process.kill()
