from database_conn import get_connection

def fetch_movements():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
            SELECT id, description, amount, movement_type, created_at
            FROM movements
            ORDER BY created_at DESC;       
        """)
        rows = cur.fetchall()
        cur.close()
        return rows
    finally:
        conn.close()

def insert_movement(description: str, amount: float, movement_type: str):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("""
             INSERT INTO movements (description, amount, movement_type)
             VALUES (%S, %S, %S)
             RETURNING id, description, amount, movement_type, created_at;              
        """, (description, amount, movement_type))
        row = cur.fetchone()
        conn.commit()
        cur.close()
        return row
    finally:
        conn.close()
        