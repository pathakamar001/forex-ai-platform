from flask import Flask, jsonify
from flask_cors import CORS
from mysql.connector import Error
from backend.config import Config
from backend.database.init_db import init_database
from backend.routes.auth_routes import auth_bp
from backend.routes.trade_routes import trade_bp
from backend.routes.prediction_routes import prediction_bp
from backend.routes.admin_routes import admin_bp


def create_app():
    app = Flask(__name__)
    CORS(app)

    app.register_blueprint(auth_bp, url_prefix='/api')
    app.register_blueprint(trade_bp, url_prefix='/api')
    app.register_blueprint(prediction_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/api')

    @app.get('/')
    def home():
        return jsonify({
            'project': 'Secure AI-Driven Forex Trading Platform',
            'status': 'running',
            'available_endpoints': [
                'POST /api/register',
                'POST /api/login',
                'GET /api/me',
                'POST /api/trade',
                'GET /api/trades',
                'PUT /api/trade/<id>/status [admin]',
                'POST /api/prediction [admin]',
                'GET /api/prediction/<pair>',
                'GET /api/predictions',
                'POST /api/fraud-alert [admin]',
                'GET /api/fraud-alerts [admin]',
                'PUT /api/fraud-alert/<id>/resolve [admin]',
                'GET /api/audit-logs [admin]',
                'GET /api/health'
            ]
        })

    @app.errorhandler(Error)
    def mysql_error(error):
        return jsonify({'error': 'Database error', 'details': str(error)}), 500

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found.'}), 404

    return app


if __name__ == '__main__':
    print('=' * 70)
    print(' Secure AI-Driven Forex Trading Platform')
    print(' Server starting on http://localhost:5000')
    print('=' * 70)
    init_database()
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=Config.DEBUG)
