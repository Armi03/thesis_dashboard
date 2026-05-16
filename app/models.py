from .db import get_db

def init_db():
    db = get_db()

    db.executescript("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        department TEXT,
        experience INTEGER
    );

    CREATE TABLE IF NOT EXISTS tasks (
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER,
        task_name TEXT,
        priority TEXT,
        assigned_date TEXT,
        due_date TEXT,
        completed_date TEXT,
        status TEXT
    );
    """)

    db.commit()