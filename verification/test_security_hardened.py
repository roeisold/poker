import json
from app import app

def test_calculate_validation():
    client = app.test_client()

    # 1. Test malformed JSON
    response = client.post('/calculate', data="invalid json", content_type='application/json')
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: Malformed JSON"

    # 2. Test 'friends' must be a list
    response = client.post('/calculate', json={'friends': 'not a list'})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: 'friends' must be a list"

    # 3. Test 'selected_chips' must be a list
    response = client.post('/calculate', json={'friends': [], 'selected_chips': 'not a list'})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: 'selected_chips' must be a list"

    # 4. Test 'chip_values' must be a dictionary
    response = client.post('/calculate', json={'friends': [], 'chip_values': 'not a dict'})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: 'chip_values' must be a dictionary"

    # 5. Test 'buy_ins' must be a dictionary
    response = client.post('/calculate', json={'friends': [], 'buy_ins': 'not a dict'})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: 'buy_ins' must be a dictionary"

    # 6. Test 'chip_counts' must be a dictionary
    response = client.post('/calculate', json={'friends': [], 'chip_counts': 'not a dict'})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: 'chip_counts' must be a dictionary"

    # 7. Test Too many players
    response = client.post('/calculate', json={'friends': [[f"P{i}", 0] for i in range(101)]})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: Too many players"

    # 8. Test Each friend entry must be [name, value]
    response = client.post('/calculate', json={'friends': ["not a list"]})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: Each friend entry must be [name, value]"

    # 9. Test Player name must be a string
    response = client.post('/calculate', json={'friends': [[123, 0]]})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: Player name must be a string"

    # 10. Test Duplicate player names detected
    response = client.post('/calculate', json={'friends': [["Alice", 0], ["alice", 0]]})
    assert response.status_code == 400
    assert response.get_json()['error'] == "Invalid request: Duplicate player names detected"

    # 11. Test valid request
    response = client.post('/calculate', json={
        'friends': [['Alice', 0], ['Bob', 0]],
        'buy_ins': {'Alice': 10, 'Bob': 0},
        'chip_counts': {'Alice': {'white': 0}, 'Bob': {'white': 40}},
        'chip_values': {'white': 0.25},
        'selected_chips': ['white']
    })
    assert response.status_code == 200
    data = response.get_json()
    assert 'transactions' in data
    assert len(data['transactions']) == 1
    assert data['transactions'][0]['payer'] == 'Alice'
    assert data['transactions'][0]['receiver'] == 'Bob'
    assert data['transactions'][0]['amount'] == 10.0

    print("All validation tests passed!")

if __name__ == "__main__":
    test_calculate_validation()
