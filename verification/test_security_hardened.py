import requests
import subprocess
import time
import os

def test_security():
    # Start the server
    process = subprocess.Popen(["python3", "app.py"])
    time.sleep(2)

    base_url = "http://127.0.0.1:5000"

    try:
        # 1. Test Security Headers
        print("Testing security headers...")
        resp = requests.get(base_url)
        headers = resp.headers
        assert headers['X-Content-Type-Options'] == 'nosniff'
        assert headers['X-Frame-Options'] == 'SAMEORIGIN'
        assert headers['Referrer-Policy'] == 'strict-origin-when-cross-origin'
        assert "base-uri 'none'" in headers['Content-Security-Policy']
        assert "form-action 'self'" in headers['Content-Security-Policy']
        print("  - Headers PASSED")

        # 2. Test /calculate Validation
        print("Testing /calculate validation...")

        # Test malformed JSON
        resp = requests.post(f"{base_url}/calculate", data="not json", headers={"Content-Type": "application/json"})
        assert resp.status_code == 400
        assert "Missing or malformed JSON" in resp.json()['error']
        print("  - Malformed JSON check PASSED")

        # Test missing friends
        resp = requests.post(f"{base_url}/calculate", json={})
        assert resp.status_code == 400
        assert "'friends' must be a list" in resp.json()['error']
        print("  - Missing friends check PASSED")

        # Test too many players
        resp = requests.post(f"{base_url}/calculate", json={"friends": [["P"+str(i), 0] for i in range(51)]})
        assert resp.status_code == 400
        assert "Player limit of 50 exceeded" in resp.json()['error']
        print("  - Player limit check PASSED")

        # Test duplicate names
        resp = requests.post(f"{base_url}/calculate", json={"friends": [["Alice", 0], ["alice", 0]]})
        assert resp.status_code == 400
        assert "Duplicate player names detected" in resp.json()['error']
        print("  - Duplicate name check PASSED")

        # Test invalid friend entry format
        resp = requests.post(f"{base_url}/calculate", json={"friends": ["Alice"]})
        assert resp.status_code == 400
        assert "Each friend entry must be [name, value]" in resp.json()['error']
        print("  - Invalid friend entry check PASSED")

        # Test invalid data types
        resp = requests.post(f"{base_url}/calculate", json={"friends": [["Alice", 0]], "chip_values": []})
        assert resp.status_code == 400
        assert "'chip_values' must be a dictionary" in resp.json()['error']
        print("  - Data type check (chip_values) PASSED")

        # Test successful calculation
        resp = requests.post(f"{base_url}/calculate", json={
            "friends": [["Alice", 0], ["Bob", 0]],
            "buy_ins": {"Alice": 10, "Bob": 0},
            "chip_counts": {"Alice": {"white": 0}, "Bob": {"white": 40}}, # Bob: 40 * 0.25 = 10
            "chip_values": {"white": 0.25},
            "selected_chips": ["white"]
        })
        assert resp.status_code == 200
        data = resp.json()
        # Alice buy_in=10, chips=0 -> -10
        # Bob buy_in=0, chips=10 -> +10
        # Total imbalance = 0. Transaction: Alice pays Bob 10.
        assert len(data['transactions']) == 1
        assert data['transactions'][0]['payer'] == 'Alice'
        assert data['transactions'][0]['receiver'] == 'Bob'
        assert data['transactions'][0]['amount'] == 10.0
        print("  - Successful calculation check PASSED")

        print("ALL SECURITY TESTS PASSED")

    finally:
        process.kill()

if __name__ == "__main__":
    test_security()
