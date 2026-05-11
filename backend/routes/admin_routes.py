from flask import Blueprint, request, jsonify
import psutil
from datetime import datetime
from backend.database.db import execute_query, get_connection
from backend.security.auth import admin_required, login_required
from backend.security.audit import log_activity

admin_bp = Blueprint('admin', __name__)


@admin_bp.post('/fraud-alert')
@admin_required
def create_fraud_alert():
    data = request.get_json(silent=True) or {}
    alert_id = execute_query(
        'INSERT INTO fraud_alerts (user_id, activity, risk_level) VALUES (%s, %s, %s)',
        (data.get('user_id'), data.get('activity', 'Manual fraud alert'), data.get('risk_level', 'medium')),
        commit=True
    )
    log_activity(request.current_user['user_id'], f'Created fraud alert {alert_id}')
    return jsonify({'message': 'Fraud alert created.', 'alert_id': alert_id}), 201


@admin_bp.get('/fraud-alerts')
@admin_required
def get_fraud_alerts():
    alerts = execute_query('SELECT * FROM fraud_alerts ORDER BY created_at DESC', fetchall=True)
    return jsonify({'count': len(alerts), 'fraud_alerts': alerts})


@admin_bp.put('/fraud-alert/<int:alert_id>/resolve')
@admin_required
def resolve_fraud_alert(alert_id):
    execute_query('UPDATE fraud_alerts SET status=%s WHERE alert_id=%s', ('resolved', alert_id), commit=True)
    log_activity(request.current_user['user_id'], f'Resolved fraud alert {alert_id}')
    return jsonify({'message': 'Fraud alert resolved.'})


@admin_bp.get('/audit-logs')
@admin_required
def get_audit_logs():
    logs = execute_query('SELECT * FROM audit_logs ORDER BY created_at DESC LIMIT 100', fetchall=True)
    return jsonify({'count': len(logs), 'audit_logs': logs})


@admin_bp.get('/health')
@login_required
def health():
    db_status = 'disconnected'
    try:
        conn = get_connection()
        if conn.is_connected():
            db_status = 'connected'
        conn.close()
    except Exception:
        db_status = 'disconnected'

    return jsonify({
        'status': 'ok',
        'database': db_status,
        'system': {
            'cpu_usage_percent': psutil.cpu_percent(interval=0.1),
            'memory_usage_percent': psutil.virtual_memory().percent,
            'memory_total_gb': round(psutil.virtual_memory().total / (1024 ** 3), 2),
            'memory_available_gb': round(psutil.virtual_memory().available / (1024 ** 3), 2),
            'disk_usage_percent': psutil.disk_usage('/').percent
        },
        'timestamp': datetime.utcnow().isoformat()
    })
