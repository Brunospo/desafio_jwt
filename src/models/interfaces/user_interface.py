from abc import ABC, abstractmethod
from src.models.entities.users import User

class UserRepositoryInterface(ABC):
    @abstractmethod
    def create_user(self, username: str, password: str) -> None:
        pass
    
    @abstractmethod
    def find_user_by_username(self, username: str) -> User:
        pass
    