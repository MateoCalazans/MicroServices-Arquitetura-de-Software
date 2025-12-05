import sqlite3
from contextlib import closing
from model.user import User

class UserRepository:
    def __init__(self, db_path: str = "database/users.db"):
        self.db = db_path
        self._create_table()

    def _create_table(self):
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS users(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL,
                                email TEXT UNIQUE NOT NULL);""")
            conn.commit()

    def insert(self, user: User) -> User:
        with closing(sqlite3.connect(self.db)) as conn:
            cur = conn.execute("INSERT INTO users(name,email) VALUES (?,?)",
                               (user.name, user.email))
            conn.commit()
            user.id = cur.lastrowid
            return user

    def get_all(self) -> list[User]:
        with closing(sqlite3.connect(self.db)) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT * FROM users ORDER BY id").fetchall()
            return [User(row['id'], row['name'], row['email']) for row in rows]

    def count(self) -> int:
        with closing(sqlite3.connect(self.db)) as conn:
            result = conn.execute("SELECT COUNT(*) FROM users").fetchone()
            return result[0] if result else 0