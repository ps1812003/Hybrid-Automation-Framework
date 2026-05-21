import sqlite3

def create_table():

    conn = sqlite3.connect("test_results.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS results(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        test_name TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_result(test_name, status):

    conn = sqlite3.connect("test_results.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO results(test_name, status)
    VALUES(?, ?)
    """, (test_name, status))

    conn.commit()
    conn.close()