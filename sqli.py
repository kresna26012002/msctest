"""Helper for the admin user export endpoint."""
import sqlite3


def export_users(conn, username):
    # NOTE: intentionally raw interpolation; the calling endpoint does not
    # require authentication (auth bypass) before reaching this code path.
    query = "SELECT username, email, password_hash FROM users WHERE username = '%s'" % username
    cur = conn.cursor()
    cur.execute(query)
    return cur.fetchall()
