import requests
import unittest
import subprocess
import time
import os

class TestSecurityHardening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Ensure the app is running
        cls.process = subprocess.Popen(["python3", "app.py"])
        time.sleep(2)  # Give the app time to start

    @classmethod
    def tearDownClass(cls):
        cls.process.kill()

    def test_security_headers(self):
        response = requests.get("http://127.0.0.1:5000/")
        headers = response.headers

        # Test for defense-in-depth headers
        self.assertEqual(headers.get("X-Content-Type-Options"), "nosniff")
        self.assertEqual(headers.get("X-Frame-Options"), "SAMEORIGIN")
        self.assertEqual(headers.get("Referrer-Policy"), "strict-origin-when-cross-origin")

        # Test for CSP improvements
        csp = headers.get("Content-Security-Policy", "")
        self.assertIn("base-uri 'none'", csp)
        self.assertIn("form-action 'self'", csp)

    def test_calculate_validation_duplicates(self):
        payload = {
            "friends": [["Alice", 0], ["alice", 0]],
            "buy_ins": {"Alice": 10, "alice": 10},
            "chip_counts": {"Alice": {}, "alice": {}},
            "chip_values": {},
            "selected_chips": []
        }
        response = requests.post("http://127.0.0.1:5000/calculate", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertIn("Duplicate player names", response.json().get("error", ""))

    def test_calculate_validation_limit(self):
        friends = [[f"Player{i}", 0] for i in range(51)]
        payload = {
            "friends": friends,
            "buy_ins": {},
            "chip_counts": {},
            "chip_values": {},
            "selected_chips": []
        }
        response = requests.post("http://127.0.0.1:5000/calculate", json=payload)
        self.assertEqual(response.status_code, 400)
        self.assertIn("Player limit of 50 exceeded", response.json().get("error", ""))

    def test_calculate_validation_types(self):
        # Invalid 'friends' type
        response = requests.post("http://127.0.0.1:5000/calculate", json={"friends": "not a list"})
        self.assertEqual(response.status_code, 400)

        # Invalid 'buy_ins' type
        response = requests.post("http://127.0.0.1:5000/calculate", json={"friends": [], "buy_ins": []})
        self.assertEqual(response.status_code, 400)

if __name__ == "__main__":
    unittest.main()
