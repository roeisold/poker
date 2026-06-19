import requests
import subprocess
import time
import sys

def check_headers():
    print("Starting server...")
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(3)

    try:
        print("Checking headers...")
        r = requests.get("http://127.0.0.1:5000")
        headers = r.headers

        required_headers = {
            'Content-Security-Policy': "default-src 'self';",
            'X-Content-Type-Options': 'nosniff',
            'X-Frame-Options': 'DENY'
        }

        all_passed = True
        for header, expected in required_headers.items():
            value = headers.get(header)
            if value and (expected in value or value == expected):
                print(f"  [PASS] {header}: {value}")
            else:
                print(f"  [FAIL] {header}: Expected {expected}, got {value}")
                all_passed = False

        if all_passed:
            print("All security headers verified successfully.")
        else:
            print("Security header verification failed.")
            sys.exit(1)

    finally:
        print("Stopping server...")
        process.kill()

if __name__ == "__main__":
    check_headers()
