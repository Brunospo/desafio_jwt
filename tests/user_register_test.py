import sys
sys.path.append('../')

from src.controllers.user_register import UserRegister

class MockUserRepository:
    def create_user(self, username: str, password: str) -> None:
        pass

def test_register_user():
    user_register_controller = UserRegister(MockUserRepository())

    username = 'jhon'
    password = 'test123'

    user = user_register_controller.register_user(username, password)
    
    assert user['type'] == 'User'
    assert user["count"] == 1
    assert user["username"] == username
