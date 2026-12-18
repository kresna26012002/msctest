import sqlite3

def get_user(username):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # Deliberately vulnerable: user input concatenated directly into SQL
    cur.execute("SELECT id, email FROM users WHERE username = '%s'" % username)
    return cur.fetchall()
