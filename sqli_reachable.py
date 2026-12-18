
from flask import Flask, request
import sqlite3

app = Flask(__name__)

def get_user(conn, username):
    # user-supplied value flows directly into SQL (vulnerable, reachable)
    query = "SELECT username, password_hash FROM users WHERE name = '" + username + "'"
    return conn.execute(query).fetchall()

@app.route("/user")
def user_route():
    username = request.args.get("username", "")
    conn = sqlite3.connect("app.db")
    rows = get_user(conn, username)   # reachable: called from live route
    conn.close()
    return {"users": [dict(zip(("username","password_hash"), r)) for r in rows]}
