"""SQLite storage for notes and tasks."""
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from .config import DATA_DIR, DB_PATH


class Storage:
    def __init__(self, path=DB_PATH):
        DATA_DIR.mkdir(exist_ok=True)
        self.path = str(path)
        self._init_db()

    @contextmanager
    def _connect(self):
        db = sqlite3.connect(self.path)
        try:
            with db:
                yield db
        finally:
            db.close()

    def _init_db(self):
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                body TEXT NOT NULL,
                created_at TEXT NOT NULL
            )""")
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                body TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )""")

    @staticmethod
    def _now():
        return datetime.now().isoformat(timespec="seconds")

    def add_note(self, body):
        with self._connect() as db:
            cur = db.execute("INSERT INTO notes(body, created_at) VALUES (?, ?)",
                             (body, self._now()))
            return cur.lastrowid

    def list_notes(self):
        with self._connect() as db:
            return db.execute(
                "SELECT id, body, created_at FROM notes ORDER BY id DESC"
            ).fetchall()

    def delete_note(self, note_id):
        with self._connect() as db:
            cur = db.execute("DELETE FROM notes WHERE id = ?", (int(note_id),))
            return cur.rowcount > 0

    def add_task(self, body):
        with self._connect() as db:
            cur = db.execute(
                "INSERT INTO tasks(body, done, created_at) VALUES (?, 0, ?)",
                (body, self._now()))
            return cur.lastrowid

    def list_tasks(self, include_done=True):
        query = "SELECT id, body, done, created_at FROM tasks"
        if not include_done:
            query += " WHERE done = 0"
        query += " ORDER BY done, id DESC"
        with self._connect() as db:
            return db.execute(query).fetchall()

    def complete_task(self, task_id):
        with self._connect() as db:
            cur = db.execute("UPDATE tasks SET done = 1 WHERE id = ?",
                             (int(task_id),))
            return cur.rowcount > 0

    def delete_task(self, task_id):
        with self._connect() as db:
            cur = db.execute("DELETE FROM tasks WHERE id = ?", (int(task_id),))
            return cur.rowcount > 0
