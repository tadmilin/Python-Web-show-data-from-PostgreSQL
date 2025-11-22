import psycopg2
from psycopg2.extras import RealDictCursor

def get_connection():
        return psycopg2.connect(
        host="localhost",
        database="movie_db",     
        user="postgres",         
        password="Tadmayer123",
    )

def get_all_movies():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM movies ORDER BY mid;")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data
