import sqlite3
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ✅ Create table safely
def create_table():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

def create_user(username, password):
    create_table()  # ✅ ensure table exists

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("INSERT INTO users VALUES (?, ?)",
              (username, hash_password(password)))

    conn.commit()
    conn.close()

def login_user(username, password):
    create_table()  # ✅ ensure table exists

    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE username=? AND password=?",
              (username, hash_password(password)))

    data = c.fetchone()
    conn.close()

    return data