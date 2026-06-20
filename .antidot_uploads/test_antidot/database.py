import sqlite3

def get_user(user_id):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = "SELECT * FROM users WHERE id = " + user_id
    cursor.execute(query)

    return cursor.fetchall()


def get_admin(user_id):
    # f-string SQL injection
    query = f"SELECT * FROM admin WHERE id = {user_id}"
    return query