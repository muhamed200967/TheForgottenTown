import os
import mariadb
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    return mariadb.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
    )


try:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT 1")
    print("SELECT 1 result:", cursor.fetchone())
    cursor.execute("SHOW TABLES")
    print("Tables:", cursor.fetchall())
    cursor.close()
    conn.close()
except mariadb.Error as e:
    print("Connection failed:", e)
