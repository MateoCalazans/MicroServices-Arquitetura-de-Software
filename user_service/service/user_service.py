from repository.user_repository import UserRepository
from model.user import User
from shared.singleton_http import HttpClient

class UserService:
    def __init__(self):
        self.repo = UserRepository()
        self.http = HttpClient()

    def create_user(self, name: str, email: str) -> User:
        user = self.repo.insert(User(None, name, email))
        self.http.post("http://localhost:5002/notify",
                       {"user_id": user.id, "message": f"Bem-vindo, {user.name}!"})
        return user

    def get_all_users(self) -> list[User]:
        return self.repo.get_all()

    def get_user_count(self) -> int:
        return self.repo.count()