import requests
import time
import subprocess
import os

def test_headers():
    print("Testing Security Headers...")
    res = requests.get("http://127.0.0.1:5000/")

    headers = res.headers
    csp = headers.get('Content-Security-Policy', '')
    xcto = headers.get('X-Content-Type-Options', '')
    xfo = headers.get('X-Frame-Options', '')
    rp = headers.get('Referrer-Policy', '')

    assert "base-uri 'none'" in csp, "CSP missing base-uri 'none'"
    assert "form-action 'self'" in csp, "CSP missing form-action 'self'"
    assert xcto == 'nosniff', f"Invalid X-Content-Type-Options: {xcto}"
    assert xfo == 'SAMEORIGIN', f"Invalid X-Frame-Options: {xfo}"
    assert rp == 'strict-origin-when-cross-origin', f"Invalid Referrer-Policy: {rp}"
    print("  PASSED: Security Headers")

def test_validation():
    print("Testing Input Validation...")
    url = "http://127.0.0.1:5000/calculate"

    # 1. Malformed JSON
    res = requests.post(url, data="not json", headers={'Content-Type': 'application/json'})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: JSON body required"
    print("  PASSED: Malformed JSON")

    # 2. Player Limit
    too_many_friends = [["Player" + str(i), 0] for i in range(51)]
    res = requests.post(url, json={"friends": too_many_friends})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: Player limit of 50 exceeded"
    print("  PASSED: Player Limit")

    # 3. Duplicate Names
    duplicates = [["Alice", 0], ["alice", 0]]
    res = requests.post(url, json={"friends": duplicates})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: Duplicate player names detected"
    print("  PASSED: Duplicate Names")

    # 4. Invalid Types
    res = requests.post(url, json={"friends": "not a list"})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: 'friends' must be a list"

    res = requests.post(url, json={"friends": [["Alice", 0]], "chip_values": "not a dict"})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: 'chip_values' must be a dictionary"

    res = requests.post(url, json={"friends": [["Alice", 0]], "selected_chips": "not a list"})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: 'selected_chips' must be a list"

    res = requests.post(url, json={"friends": [["Alice", 0]], "buy_ins": "not a dict"})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: 'buy_ins' must be a dictionary"

    res = requests.post(url, json={"friends": [["Alice", 0]], "chip_counts": "not a dict"})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: 'chip_counts' must be a dictionary"
    print("  PASSED: Invalid Types")

    # 5. Invalid Friend Entry
    res = requests.post(url, json={"friends": [["Alice", 0, "extra"]]})
    assert res.status_code == 400
    assert res.json()['error'] == "Invalid request: Each friend entry must be [name, value]"
    print("  PASSED: Invalid Friend Entry")

    # 6. Valid Request
    valid_data = {
        "friends": [["Alice", 0], ["Bob", 0]],
        "buy_ins": {"Alice": 10, "Bob": 0},
        "chip_counts": {"Alice": {}, "Bob": {"white": 40}},
        "chip_values": {"white": 0.25},
        "selected_chips": ["white"]
    }
    res = requests.post(url, json=valid_data)
    assert res.status_code == 200
    assert 'transactions' in res.json()
    print("  PASSED: Valid Request")

if __name__ == "__main__":
    # Start the server
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)
    try:
        test_headers()
        test_validation()
    except Exception as e:
        print(f"FAILED: {e}")
        exit(1)
    finally:
        process.kill()
