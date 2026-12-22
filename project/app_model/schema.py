
"""
schema.py - Create the database tables.
"""


def create_user_table(conn):

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    conn.commit()


def create_cases_table(conn):

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            species TEXT NOT NULL,
            observation_date TEXT,
            location TEXT,
            condition TEXT,
            status TEXT DEFAULT 'Open',
            notes TEXT
        )
    """)

    conn.commit()
