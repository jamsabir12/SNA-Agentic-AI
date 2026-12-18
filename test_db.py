from db import get_connection

conn = get_connection()
try:
    with conn.cursor() as cur:
        cur.execute("SELECT current_database();")
        print("Database connection successful!")
        print("Connected database:", cur.fetchone()[0])
finally:
    conn.close()
