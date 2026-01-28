import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="backend_api_web",
        user="postgres",
        password="Rodlaverarena14!"
    )
    
