import sys
sys.path.append('../')

from datetime import datetime
from src.controllers.list_order import ListOrder
import pytest

class MockOrder:
    def __init__(self, order_id: int, order_description: str, user_id: int, order_date: datetime) -> None:
        self.id = order_id
        self.order_description = order_description
        self.user_id = user_id
        self.order_date = order_date

    def to_dict(self):
        return {
            "id": self.id,
            "order_description": self.order_description,
            "user_id": self.user_id,
            "order_date": self.order_date.isoformat()
        }      

class MockUser:
    def __init__(self) -> None:
        self.id = 1
        self.username = "john_doe"
        self.password = 'mypassword'
        self.orders = [
              MockOrder(
                  order_id=1,
                  order_description='Mouse Gamer',
                  user_id='1',
                  order_date=datetime(2025, 10, 10, 14, 30)
              ),
              MockOrder(
                  order_id=2,
                  order_description='Teclado Mecânico',
                  user_id='1',
                  order_date=datetime(2025, 10, 11, 9, 15)
              )
          ]
        
class MockUserNoOrders:
    def __init__(self) -> None:
        self.id = 1
        self.username = "john_doe"
        self.password = 'mypassword'
        self.orders = []

class MockUserRepository:
    def find_user_by_username(self, username: str) -> MockUser:
        return MockUser()
    
class MockUserRepositoryNoOrders:
    def find_user_by_username(self, username: str) -> MockUser:
        return MockUserNoOrders()
    
class MockUserRepositoryNoUser:
    def find_user_by_username(self, username: str) -> MockUser:
        return []

def test_list_order_success():
    list_order_controller = ListOrder(MockUserRepository())

    username = "john_doe"

    response = list_order_controller.list_order(username)

    assert response['count'] == 2
    assert response['orders'] == [{'id': 1, 'order_description': 'Mouse Gamer', 'user_id': '1', 'order_date': '2025-10-10T14:30:00'}, {'id': 2, 'order_description': 'Teclado Mecânico', 'user_id': '1', 'order_date': '2025-10-11T09:15:00'}]

def test_list_no_order():
    list_order_controller = ListOrder(MockUserRepositoryNoOrders())

    username = "john_doe"

    response = list_order_controller.list_order(username)

    assert response['count'] == 0
    assert response['orders'] == []

def test_list_no_user():
    list_order_controller = ListOrder(MockUserRepositoryNoUser())

    username = "john_doe"

    with pytest.raises(Exception):
        list_order_controller.list_order(username)
