from database_conn import get_connection

CREATE_MOVEMENTS_TABLE = """
CREATE TABLE IF NOT EXISTS movements(
    id  SERIAL PRIMARY KEY,
    description TEXT NOT NULL,
    amount NUMERIC(10,2) NOT NULL,
    movement_type VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(CREATE_MOVEMENTS_TABLE)
    conn.commit()
    cursor.close()
    conn.close()
    print("Table created")
    
if __name__ == "__main__":
    create_tables()