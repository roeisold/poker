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
            'Content-Security-Policy': "default-src 'self'",
            'X-Content-Type-Options': 'nosniff',
            'X-Frame-Options': 'DENY',
            'Referrer-Policy': 'strict-origin-when-cross-origin'
        }

        for header, expected_part in expected_headers.items():
            if header not in headers:
                print(f"  FAILED: {header} missing")
                return False
            if expected_part not in headers[header]:
                print(f"  FAILED: {header} value '{headers[header]}' does not contain '{expected_part}'")
                return False
            print(f"  PASSED: {header} is present and correct")
        return True
    except Exception as e:
        print(f"  ERROR testing headers: {e}")
        return False

def test_api_validation():
    print("\nTesting API validation...")
    url = "http://127.0.0.1:5000/calculate"

    # 1. Invalid JSON
    print("  Testing invalid JSON...")
    res = requests.post(url, data="not json", headers={'Content-Type': 'application/json'})
    if res.status_code != 400 or "error" not in res.json():
        print(f"    FAILED: Expected 400 for invalid JSON, got {res.status_code}")
        return False
    print("    PASSED: Invalid JSON handled")

    # 2. Too many players
    print("  Testing player limit...")
    long_friends = [["Player", 0]] * 101
    res = requests.post(url, json={"friends": long_friends})
    if res.status_code != 400 or "Too many players" not in res.json().get("error", ""):
        print(f"    FAILED: Expected 400 for 101 players, got {res.status_code}")
        return False
    print("    PASSED: Player limit enforced")

    # 3. Invalid friend format
    print("  Testing invalid friend format...")
    res = requests.post(url, json={"friends": ["not a list"]})
    if res.status_code != 400:
        print(f"    FAILED: Expected 400 for invalid friend format, got {res.status_code}")
        return False
    print("    PASSED: Friend format validated")

    # 4. Numeric validation
    print("  Testing numeric validation (invalid buy-in)...")
    payload = {
        "friends": [["Alice", 0], ["Bob", 0]],
        "buy_ins": {"Alice": "not a number", "Bob": 0},
        "chip_counts": {"Alice": {"white": 10}, "Bob": {"white": 0}},
        "chip_values": {"white": 1},
        "selected_chips": ["white"]
    }
    res = requests.post(url, json=payload)
    if res.status_code != 200:
        print(f"    FAILED: Expected 200 (graceful fallback), got {res.status_code}: {res.text}")
        return False
    # Alice should have 0 buy_in (fallback) and 10 chips = +10
    # Bob should have 0 buy_in and 0 chips = 0
    # Imbalance = 10 / 2 = 5 adjustment
    # Alice final = 10 - 5 = 5
    # Bob final = 0 - 5 = -5
    summary = {p['name']: p['profit_loss_original'] for p in res.json()['players_summary']}
    if summary['Alice'] != 10:
         print(f"    FAILED: Alice profit should be 10, got {summary['Alice']}")
         return False
    print("    PASSED: Numeric validation handled (fallback to 0)")

    return True

if __name__ == "__main__":
    # Ensure app is running
    subprocess.run("kill $(lsof -t -i :5000) 2>/dev/null || true", shell=True)
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)

    success = True
    try:
        success &= test_security_headers()
        success &= test_api_validation()
    finally:
        process.kill()

    if not success:
        exit(1)
    print("\nALL SECURITY CHECKS PASSED")
