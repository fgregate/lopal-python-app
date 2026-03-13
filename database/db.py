import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'progresso_lopal.db')

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT UNIQUE,
            xp INTEGER DEFAULT 0,
            streak INTEGER DEFAULT 0,
            last_active TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS module_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            module_id TEXT,
            completed BOOLEAN DEFAULT 0,
            UNIQUE(user_id, module_id)
        )
    ''')
    
    # Initialize default user if not exists
    cursor.execute("INSERT OR IGNORE INTO user_progress (user_id, xp) VALUES ('default', 0)")
    
    conn.commit()
    conn.close()

def get_user_xp(user_id="default"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT xp FROM user_progress WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else 0

def add_xp(amount, user_id="default"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE user_progress SET xp = xp + ? WHERE user_id = ?", (amount, user_id))
    conn.commit()
    conn.close()

def get_module_completion(module_id, user_id="default"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT completed FROM module_progress WHERE user_id = ? AND module_id = ?", (user_id, module_id))
    row = cursor.fetchone()
    conn.close()
    return bool(row[0]) if row else False

def complete_module(module_id, user_id="default"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO module_progress (user_id, module_id, completed) VALUES (?, ?, 0)", (user_id, module_id))
    cursor.execute("UPDATE module_progress SET completed = 1 WHERE user_id = ? AND module_id = ?", (user_id, module_id))
    conn.commit()
    conn.close()

# Iniciar banco ao importar
init_db()
