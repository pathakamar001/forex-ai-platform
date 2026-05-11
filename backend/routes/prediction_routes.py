from flask import Blueprint, request, jsonify
from backend.ai.predictor import ForexPredictor
from backend.database.db import execute_query
from backend.security.auth import login_required, admin_required
from backend.security.audit import log_activity

prediction_bp = Blueprint('predictions', __name__)
predictor = ForexPredictor()


@prediction_bp.get('/prediction/<path:currency_pair>')
@login_required
def get_prediction(currency_pair):
    result = predictor.predict(currency_pair)
    prediction_id = execute_query(
        'INSERT INTO predictions (currency_pair, predicted_price, signal, confidence_score) VALUES (%s, %s, %s, %s)',
        (result['currency_pair'], result['predicted_price'], result['signal'], result['confidence_score']),
        commit=True
    )
    result['prediction_id'] = prediction_id
    log_activity(request.current_user['user_id'], f'Requested prediction for {result["currency_pair"]}')
    return jsonify(result)


@prediction_bp.post('/prediction')
@admin_required
def create_prediction():
    data = request.get_json(silent=True) or {}
    result = predictor.predict(data.get('currency_pair', 'EUR/USD'))
    prediction_id = execute_query(
        'INSERT INTO predictions (currency_pair, predicted_price, signal, confidence_score) VALUES (%s, %s, %s, %s)',
        (result['currency_pair'], result['predicted_price'], result['signal'], result['confidence_score']),
        commit=True
    )
    result['prediction_id'] = prediction_id
    return jsonify({'message': 'Prediction created.', 'prediction': result}), 201


@prediction_bp.get('/predictions')
@login_required
def get_predictions():
    predictions = execute_query('SELECT * FROM predictions ORDER BY created_at DESC LIMIT 50', fetchall=True)
    return jsonify({'count': len(predictions), 'predictions': predictions})
