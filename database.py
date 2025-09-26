import sqlite3

DB_NAME = "books.db"

def init_db():
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            catagory TEXT,
            rating REAL,
            price REAL
        )
        """)
        conn.commit()
        conn.close()

def execute_query( query:str, params:tuple = (), fetch:bool = False):
    with sqlite3.connect(DB_NAME) as conn :
        cursor = conn.cursor()
        cursor.execute(query, params)
        if fetch:
            return cursor.fetchall()
        conn.commit()