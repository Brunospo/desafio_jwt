# pylint: disable=all

import sys
sys.path.append('../')

from src.controllers.user_login import LoginUser
from src.models.entities.users import User
from src.drivers.password_handler import PasswordHandler
import pytest

password_handler = PasswordHandler()
hashed_password = password_handler.encrypt_password("password123")

class MockUserRepository:
    def find_user_by_username(self, username: str) -> User:
        return User(id=1, username="john_doe", password=hashed_password)
    
class MockUserRepositoryError:
    def find_user_by_username(self, username: str) -> User:
        return None

def test_login_user_success():
    user_login_controller = LoginUser(MockUserRepository())

    username = "jhon_doe"
    password = "password123"

    response = user_login_controller.login_user(username, password)
    
    assert response['access'] is True
    assert response['username'] == username
    assert response['token'] is not None

def test_login_user_incorrect_password():
    user_login_controller = LoginUser(MockUserRepository())

    username = "jhon_doe"
    password = "password"

    with pytest.raises(Exception):
        user_login_controller.login_user(username, password)

def test_login_user_incorrect_username():
    user_login_controller = LoginUser(MockUserRepositoryError())

    username = "jhon"
    password = "password123"

    with pytest.raises(Exception):
        user_login_controller.login_user(username, password)
