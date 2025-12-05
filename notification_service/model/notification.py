from dataclasses import dataclass
from datetime import datetime

@dataclass
class Notification:
    id: int | None
    user_id: int
    message: str
    created_at: datetime