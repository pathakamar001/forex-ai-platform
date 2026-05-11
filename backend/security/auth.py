from functools import wraps
from datetime import datetime, timedelta, timezone
import bcrypt
import jwt
from flask import request, jsonify
from backend.config import Config
from backend.database.db import execute_query


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


def create_token(user: dict) -> str:
    payload = {
        'user_id': user['user_id'],
        'email': user['email'],
        'role': user['role'],
        'exp': datetime.now(timezone.utc) + timedelta(hours=Config.JWT_EXPIRES_HOURS)
    }
    return jwt.encode(payload, Config.JWT_SECRET, algorithm='HS256')


def decode_token(token: str):
    return jwt.decode(token, Config.JWT_SECRET, algorithms=['HS256'])


def get_current_user():
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return None
    token = auth_header.replace('Bearer ', '').strip()
    try:
        payload = decode_token(token)
        return execute_query('SELECT user_id, username, email, role, is_active, created_at FROM users WHERE user_id=%s', (payload['user_id'],), fetchone=True)
    except Exception:
        return None


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = get_current_user()
        if not user:
            return jsonify({'error': 'Unauthorized. Please log in.'}), 401
        if not user.get('is_active'):
            return jsonify({'error': 'Account disabled.'}), 403
        request.current_user = user
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = get_current_user()
        if not user:
            return jsonify({'error': 'Unauthorized. Please log in.'}), 401
        if user.get('role') != 'admin':
            return jsonify({'error': 'Admin access required.'}), 403
        request.current_user = user
        return fn(*args, **kwargs)
    return wrapper
