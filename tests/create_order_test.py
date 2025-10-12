import sys
sys.path.append('../')

from src.models.entities.users import User
from src.controllers.create_order import CreateOrder
import pytest

class MockOrderRepository:
    def create_order(self, order_description: str, user_id: int):
        pass

class MockUserRepository:
    def find_user_by_username(self, username: str) -> User:
        return User(id=1, username="john_doe", password='hashed_password')
    
class MockUserRepositoryError:
    def find_user_by_username(self, username: str) -> User:
        return None

def test_create_order_success()  :
    create_order_controller = CreateOrder(MockOrderRepository(), MockUserRepository())

    order_description = 'Mouse'
    username="john_doe"

    response = create_order_controller.create_order(username, order_description)
    
    assert response['order_description'] is not None
    assert response['order_description'] == 'Mouse'
    assert response['type'] == 'Order'

def test_create_order_error()  :
    create_order_controller = CreateOrder(MockOrderRepository(), MockUserRepositoryError())

    order_description = 'Mouse'
    username="john_doe"

    with pytest.raises(Exception):
        create_order_controller.create_order(username, order_description)
    