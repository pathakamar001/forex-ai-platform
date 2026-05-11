# API Testing Examples

Use Postman or Thunder Client in VS Code.

## Register
POST http://localhost:5000/api/register

```json
{
  "username": "Amar",
  "email": "amar@example.com",
  "password": "Password123"
}
```

## Login
POST http://localhost:5000/api/login

```json
{
  "email": "amar@example.com",
  "password": "Password123"
}
```

Copy the token from login response.

## Protected Endpoints
Add header:

```text
Authorization: Bearer YOUR_TOKEN_HERE
```

## Place Trade
POST http://localhost:5000/api/trade

```json
{
  "currency_pair": "EUR/USD",
  "trade_type": "buy",
  "amount": 1000,
  "price": 1.085
}
```
