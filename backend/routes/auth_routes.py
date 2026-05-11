from flask import Blueprint, request, jsonify
from backend.database.db import execute_query
from backend.security.auth import hash_password, verify_password, create_token, login_required
from backend.security.mfa import generate_mfa_secret, verify_mfa_code, get_current_otp
from backend.security.audit import log_activity
from backend.utils.validators import required_fields

auth_bp = Blueprint('auth', __name__)


@auth_bp.post('/register')
def register():
    data = request.get_json(silent=True) or {}
    missing = required_fields(data, ['username', 'email', 'password'])
    if missing:
        return jsonify({'error': f'Missing fields: {missing}'}), 400

    existing = execute_query('SELECT user_id FROM users WHERE email=%s', (data['email'],), fetchone=True)
    if existing:
        return jsonify({'error': 'Email already registered.'}), 409

    secret = generate_mfa_secret()
    user_id = execute_query(
        'INSERT INTO users (username, email, password_hash, role, mfa_secret) VALUES (%s, %s, %s, %s, %s)',
        (data['username'], data['email'], hash_password(data['password']), data.get('role', 'trader'), secret),
        commit=True
    )
    log_activity(user_id, 'User registered')
    return jsonify({
        'message': 'User registered successfully.',
        'user_id': user_id,
        'mfa_secret': secret,
        'demo_otp': get_current_otp(secret)
    }), 201


@auth_bp.post('/login')
def login():
    data = request.get_json(silent=True) or {}
    missing = required_fields(data, ['email', 'password'])
    if missing:
        return jsonify({'error': f'Missing fields: {missing}'}), 400

    user = execute_query('SELECT * FROM users WHERE email=%s', (data['email'],), fetchone=True)
    if not user or not verify_password(data['password'], user['password_hash']):
        return jsonify({'error': 'Invalid email or password.'}), 401

    if data.get('mfa_code') and not verify_mfa_code(user['mfa_secret'], data.get('mfa_code')):
        return jsonify({'error': 'Invalid MFA code.'}), 401

    token = create_token(user)
    log_activity(user['user_id'], 'User logged in')
    return jsonify({
        'message': 'Login successful.',
        'token': token,
        'role': user['role'],
        'user_id': user['user_id'],
        'demo_otp': get_current_otp(user['mfa_secret'])
    })


@auth_bp.get('/me')
@login_required
def me():
    return jsonify(request.current_user)
