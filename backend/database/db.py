import mysql.connector
from mysql.connector import Error
from backend.config import Config


def get_connection(database=True):
    config = {
        'host': Config.DB_HOST,
        'user': Config.DB_USER,
        'password': Config.DB_PASSWORD,
        'autocommit': False,
    }
    if database:
        config['database'] = Config.DB_NAME
    return mysql.connector.connect(**config)


def execute_query(query, params=None, fetchone=False, fetchall=False, commit=False):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params or ())
        result = None
        if fetchone:
            result = cursor.fetchone()
        elif fetchall:
            result = cursor.fetchall()
        if commit:
            conn.commit()
            result = cursor.lastrowid
        return result
    except Error as exc:
        if conn:
            conn.rollback()
        raise exc
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()
