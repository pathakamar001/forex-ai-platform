import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'forex_ai_platform')
    JWT_SECRET = os.getenv('JWT_SECRET', 'dev_secret_change_me')
    JWT_EXPIRES_HOURS = int(os.getenv('JWT_EXPIRES_HOURS', '24'))
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
