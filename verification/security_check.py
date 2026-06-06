import requests
import subprocess
import time

def test_security():
    # Start app
    proc = subprocess.Popen(["python3", "app.py"])
    time.sleep(2)

    try:
        # Check headers
        resp = requests.get("http://127.0.0.1:5000/")
        headers = resp.headers
        print(f"CSP: {headers.get('Content-Security-Policy')}")
        print(f"X-Content-Type-Options: {headers.get('X-Content-Type-Options')}")
        print(f"X-Frame-Options: {headers.get('X-Frame-Options')}")
        print(f"Referrer-Policy: {headers.get('Referrer-Policy')}")

        assert headers.get('X-Content-Type-Options') == 'nosniff'
        assert headers.get('X-Frame-Options') == 'DENY'
        assert headers.get('Referrer-Policy') == 'strict-origin-when-cross-origin'

        # Check player limit
        large_data = {
            "friends": [["Player " + str(i), 0] for i in range(101)],
            "buy_ins": {},
            "chip_counts": {},
            "chip_values": {},
            "selected_chips": []
        }
        resp = requests.post("http://127.0.0.1:5000/calculate", json=large_data)
        print(f"Large request status: {resp.status_code}")
        assert resp.status_code == 400
        assert "Too many players" in resp.json().get("error", "")

        # Check malformed JSON
        resp = requests.post("http://127.0.0.1:5000/calculate", data="not json", headers={"Content-Type": "application/json"})
        print(f"Malformed JSON status: {resp.status_code}")
        assert resp.status_code == 400

        # Check type validation
        invalid_data = {
            "friends": "not a list"
        }
        resp = requests.post("http://127.0.0.1:5000/calculate", json=invalid_data)
        print(f"Invalid friends type status: {resp.status_code}")
        assert resp.status_code == 400

        print("ALL SECURITY CHECKS PASSED")
    finally:
        proc.kill()

if __name__ == "__main__":
    test_security()
