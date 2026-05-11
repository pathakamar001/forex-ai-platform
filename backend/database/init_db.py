from pathlib import Path
from mysql.connector import Error
from backend.database.db import get_connection
from backend.config import Config


def init_database():
    schema_path = Path(__file__).with_name('schema.sql')
    schema_sql = schema_path.read_text(encoding='utf-8')
    statements = [s.strip() for s in schema_sql.split(';') if s.strip()]

    conn = None
    cursor = None
    try:
        conn = get_connection(database=False)
        cursor = conn.cursor()
        for statement in statements:
            cursor.execute(statement)
        conn.commit()
        print(f'Database ready: {Config.DB_NAME}')
    except Error as exc:
        print('Database setup error:', exc)
        print('Check your .env MySQL username/password and make sure MySQL is running.')
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()


if __name__ == '__main__':
    init_database()
