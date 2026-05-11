from flask import Blueprint, request, jsonify
from backend.database.db import execute_query
from backend.security.auth import login_required, admin_required
from backend.security.audit import log_activity
from backend.utils.validators import required_fields

trade_bp = Blueprint('trades', __name__)


@trade_bp.post('/trade')
@login_required
def place_trade():
    data = request.get_json(silent=True) or {}
    missing = required_fields(data, ['currency_pair', 'trade_type', 'amount', 'price'])
    if missing:
        return jsonify({'error': f'Missing fields: {missing}'}), 400

    if data['trade_type'] not in ['buy', 'sell']:
        return jsonify({'error': 'trade_type must be buy or sell.'}), 400

    trade_id = execute_query(
        'INSERT INTO trades (user_id, currency_pair, trade_type, amount, price) VALUES (%s, %s, %s, %s, %s)',
        (request.current_user['user_id'], data['currency_pair'], data['trade_type'], data['amount'], data['price']),
        commit=True
    )

    if float(data['amount']) >= 100000:
        execute_query(
            'INSERT INTO fraud_alerts (user_id, activity, risk_level) VALUES (%s, %s, %s)',
            (request.current_user['user_id'], f'Large trade amount detected: {data["amount"]}', 'high'),
            commit=True
        )

    log_activity(request.current_user['user_id'], f'Placed trade {trade_id}')
    return jsonify({'message': 'Trade placed successfully.', 'trade_id': trade_id}), 201


@trade_bp.get('/trades')
@login_required
def get_trades():
    user = request.current_user
    if user['role'] == 'admin':
        trades = execute_query('SELECT * FROM trades ORDER BY created_at DESC', fetchall=True)
    else:
        trades = execute_query('SELECT * FROM trades WHERE user_id=%s ORDER BY created_at DESC', (user['user_id'],), fetchall=True)
    return jsonify({'count': len(trades), 'trades': trades})


@trade_bp.put('/trade/<int:trade_id>/status')
@admin_required
def update_trade_status(trade_id):
    data = request.get_json(silent=True) or {}
    status = data.get('status')
    if status not in ['pending', 'approved', 'rejected']:
        return jsonify({'error': 'status must be pending, approved, or rejected.'}), 400
    execute_query('UPDATE trades SET status=%s WHERE trade_id=%s', (status, trade_id), commit=True)
    log_activity(request.current_user['user_id'], f'Updated trade {trade_id} to {status}')
    return jsonify({'message': 'Trade status updated.'})
