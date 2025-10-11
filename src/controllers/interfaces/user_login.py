from abc import ABC, abstractmethod

class UserLoginInterface(ABC):
    @abstractmethod
    def login_user(self, username: str, password: str) -> dict:
        pass
    