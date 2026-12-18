import json
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise ValueError("DATABASE_URL is missing. Create a .env file.")
    return psycopg2.connect(database_url)

def save_execution(user_request, tool_used, result):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO execution_history (user_request, tool_used, result)
                VALUES (%s, %s, %s::jsonb)
                """,
                (user_request, tool_used, json.dumps(result))
            )
        conn.commit()
    finally:
        conn.close()
