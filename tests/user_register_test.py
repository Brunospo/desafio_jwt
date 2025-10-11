import sys
sys.path.append('../')

from src.models.entities.users import User
from src.controllers.user_register import UserRegister
import pytest

class MockUserRepository:
    def create_user(self, username: str, password: str) -> None:
        pass
    def find_user_by_username(self, username: str) -> User:
        return None
    
class MockUserRepositoryError:
    def find_user_by_username(self, username: str) -> User:
        return User(id=1, username="john_doe", password='hashed_password')

def test_register_user():
    user_register_controller = UserRegister(MockUserRepository())

    username = 'jhon'
    password = 'test123'

    user = user_register_controller.register_user(username, password)
    
    assert user['type'] == 'User'
    assert user["count"] == 1
    assert user["username"] == username

def test_register_existing_user():
    user_register_controller = UserRegister(MockUserRepositoryError())

    username = 'jhon'
    password = 'test123'

    with pytest.raises(Exception):
        user_register_controller.register_user(username, password)
    
