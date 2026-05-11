# Secure AI-Driven Forex Trading Platform

A complete VS Code-ready capstone project with:

- Flask backend API
- MySQL database schema and auto table creation
- JWT authentication
- bcrypt password hashing
- Role-Based Access Control for admin/trader
- MFA secret generation and verification
- AI Forex prediction module
- Fraud alert system
- Audit logs
- Health monitoring
- Frontend dashboard using HTML, CSS, and JavaScript

## 1. Open in VS Code

Open this folder in VS Code:

```bash
forex-ai-platform-complete
```

## 2. Create virtual environment

Windows PowerShell:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Mac/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Setup MySQL

Create a MySQL database:

```sql
CREATE DATABASE forex_ai_platform;
```

Then copy `.env.example` to `.env` and update your MySQL username/password.

## 5. Run backend

```bash
python app.py
```

Backend will run at:

```text
http://localhost:5000
```

## 6. Open frontend

Open this file in browser:

```text
frontend/index.html
```

Or use VS Code Live Server extension.

## Default API Endpoints

- POST /api/register
- POST /api/login
- GET /api/me
- POST /api/trade
- GET /api/trades
- PUT /api/trade/<id>/status
- POST /api/prediction
- GET /api/prediction/<pair>
- GET /api/predictions
- POST /api/fraud-alert
- GET /api/fraud-alerts
- PUT /api/fraud-alert/<id>/resolve
- GET /api/audit-logs
- GET /api/health

## Create Admin User

Register normally, then change the user's role in MySQL:

```sql
UPDATE users SET role='admin' WHERE email='your@email.com';
```

## Notes

This is a student project version. Do not use it for real Forex trading or real financial transactions.
