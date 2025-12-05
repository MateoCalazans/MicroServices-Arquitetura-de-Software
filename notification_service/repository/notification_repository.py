import sqlite3, datetime
from contextlib import closing
from model.notification import Notification

class NotificationRepository:
    def __init__(self, db_path="database/notifications.db"):
        self.db = db_path
        self._create_table()

    def _create_table(self):
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS notifications(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                user_id INTEGER NOT NULL,
                                message TEXT NOT NULL,
                                created_at TEXT NOT NULL);""")
            conn.commit()

    def insert(self, n: Notification) -> Notification:
        n.created_at = datetime.datetime.utcnow()
        with closing(sqlite3.connect(self.db)) as conn:
            cur = conn.execute("INSERT INTO notifications(user_id,message,created_at) VALUES (?,?,?)",
                               (n.user_id, n.message, n.created_at.isoformat()))
            conn.commit()
            n.id = cur.lastrowid
            return n

    def get_all(self) -> list[Notification]:
        with closing(sqlite3.connect(self.db)) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("SELECT * FROM notifications ORDER BY id DESC").fetchall()
            notifications = []
            for row in rows:
                n = Notification(row['id'], row['user_id'], row['message'], 
                               datetime.datetime.fromisoformat(row['created_at']))
                notifications.append(n)
            return notifications

    def count(self) -> int:
        with closing(sqlite3.connect(self.db)) as conn:
            result = conn.execute("SELECT COUNT(*) FROM notifications").fetchone()
            return result[0] if result else 0