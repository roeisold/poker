import requests
import json
import time
import subprocess

def run_app():
    return subprocess.Popen(["python3", "app.py"])

def check_headers():
    print("Checking security headers...")
    try:
        r = requests.get('http://127.0.0.1:5000/')
        headers = r.headers
        expected = {
            'X-Content-Type-Options': 'nosniff',
            'X-Frame-Options': 'DENY',
            'Referrer-Policy': 'strict-origin-when-cross-origin',
            'Content-Security-Policy': "default-src 'self'; script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; style-src 'self' https://cdn.jsdelivr.net 'unsafe-inline'; img-src 'self' data:;"
        }

        for h, val in expected.items():
            if h not in headers:
                print(f"  FAILED: Missing header {h}")
            elif headers[h] != val:
                print(f"  FAILED: Header {h} has value '{headers[h]}', expected '{val}'")
            else:
                print(f"  PASSED: {h} is set correctly.")
    except Exception as e:
        print(f"Error checking headers: {e}")

def check_calculate_validation():
    print("\nChecking /calculate validation...")
    url = 'http://127.0.0.1:5000/calculate'

    test_cases = [
        {
            "name": "Malformed JSON",
            "data": "not json",
            "expected_status": 400,
            "expected_error": "Malformed JSON"
        },
        {
            "name": "Friends not a list",
            "data": {"friends": "not a list"},
            "expected_status": 400,
            "expected_error": "friends must be a list"
        },
        {
            "name": "Too many players",
            "data": {"friends": [["P"+str(i), 0] for i in range(101)]},
            "expected_status": 400,
            "expected_error": "too many players"
        },
        {
            "name": "Invalid friend entry",
            "data": {"friends": [[123, 0]]},
            "expected_status": 400,
            "expected_error": "Each friend entry must be [name, value]"
        },
        {
            "name": "Malformed buy_ins",
            "data": {"friends": [["Alice", 0]], "buy_ins": "not a dict"},
            "expected_status": 400,
            "expected_error": "buy_ins must be a dictionary"
        },
        {
            "name": "Invalid buy_in value (should be handled gracefully)",
            "data": {"friends": [["Alice", 0]], "buy_ins": {"Alice": "not a number"}},
            "expected_status": 200,
            "expected_error": None
        }
    ]

    for tc in test_cases:
        try:
            if tc["data"] == "not json":
                r = requests.post(url, data=tc["data"], headers={'Content-Type': 'application/json'})
            else:
                r = requests.post(url, json=tc["data"])

            print(f"Case '{tc['name']}': Status {r.status_code}")
            if tc["expected_status"] == 200:
                if r.status_code == 200:
                    print(f"  PASSED")
                else:
                    print(f"  FAILED: Expected 200, got {r.status_code}. Response: {r.text}")
            else:
                if r.status_code == tc["expected_status"] and tc["expected_error"] in r.json().get("error", ""):
                    print(f"  PASSED: Got expected error '{tc['expected_error']}'")
                else:
                    print(f"  FAILED: Expected status {tc['expected_status']} with error '{tc['expected_error']}', got {r.status_code} and {r.text}")
        except Exception as e:
            print(f"Error checking {tc['name']}: {e}")

if __name__ == "__main__":
    p = run_app()
    time.sleep(2)
    try:
        check_headers()
        check_calculate_validation()
    finally:
        p.kill()
