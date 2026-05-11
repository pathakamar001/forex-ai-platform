from flask import request
from backend.database.db import execute_query


def log_activity(user_id, activity):
    ip_address = request.remote_addr if request else 'system'
    try:
        execute_query(
            'INSERT INTO audit_logs (user_id, activity, ip_address) VALUES (%s, %s, %s)',
            (user_id, activity, ip_address),
            commit=True
        )
    except Exception as exc:
        print('Audit log error:', exc)
