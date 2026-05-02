import sqlite3

conn = sqlite3.connect("bot.db")
cursor = conn.cursor()

def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        messages INTEGER DEFAULT 0,
        xp INTEGER DEFAULT 0,
        level INTEGER DEFAULT 1
    )
    """)
    conn.commit()

def add_xp(user_id: int):
    cursor.execute("""
    INSERT INTO users (user_id, messages, xp)
    VALUES (?, 1, 5)
    ON CONFLICT(user_id) DO UPDATE SET 
        messages = messages + 1,
        xp = xp + 5
    """, (user_id,))
    conn.commit()

def get_user(user_id: int):
    cursor.execute("SELECT xp, level FROM users WHERE user_id = ?", (user_id,))
    return cursor.fetchone()

def update_level(user_id: int, level: int):
    cursor.execute("UPDATE users SET level = ? WHERE user_id = ?", (level, user_id))
    conn.commit()