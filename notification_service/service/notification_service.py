from repository.notification_repository import NotificationRepository
from model.notification import Notification

class NotificationService:
    def __init__(self):
        self.repo = NotificationRepository()

    def notify(self, user_id: int, message: str) -> Notification:
        return self.repo.insert(Notification(None, user_id, message, None))

    def get_all_notifications(self) -> list[Notification]:
        return self.repo.get_all()

    def get_notification_count(self) -> int:
        return self.repo.count()