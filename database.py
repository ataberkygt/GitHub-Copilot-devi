import sqlite3

def init_db():
    conn = sqlite3.connect('scores.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            score INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('scores.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_top_scores(limit=5):
    conn = get_db_connection()
    scores = conn.execute('SELECT username, score FROM scores ORDER BY score ASC LIMIT ?', (limit,)).fetchall()
    conn.close()
    return scores

def add_score(username, score):
    conn = get_db_connection()
    conn.execute('INSERT INTO scores (username, score) VALUES (?, ?)', (username, score))
    conn.commit()
    conn.close()