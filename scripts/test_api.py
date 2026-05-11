import requests

BASE_URL = 'http://localhost:5000/api'

register_payload = {
    'username': 'Amar',
    'email': 'amar@example.com',
    'password': 'Password123'
}

print('Registering user...')
r = requests.post(f'{BASE_URL}/register', json=register_payload)
print(r.status_code, r.json())

print('Logging in...')
r = requests.post(f'{BASE_URL}/login', json={
    'email': register_payload['email'],
    'password': register_payload['password']
})
print(r.status_code, r.json())
token = r.json().get('token')
headers = {'Authorization': f'Bearer {token}'}

print('Profile...')
r = requests.get(f'{BASE_URL}/me', headers=headers)
print(r.status_code, r.json())

print('Prediction...')
r = requests.get(f'{BASE_URL}/prediction/EUR-USD', headers=headers)
print(r.status_code, r.json())

print('Place trade...')
r = requests.post(f'{BASE_URL}/trade', headers=headers, json={
    'currency_pair': 'EUR/USD',
    'trade_type': 'buy',
    'amount': 1000,
    'price': 1.085
})
print(r.status_code, r.json())

print('Trades...')
r = requests.get(f'{BASE_URL}/trades', headers=headers)
print(r.status_code, r.json())
