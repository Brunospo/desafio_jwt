import sys
sys.path.append('../')

from src.views.user_register_view import UserRegisterView
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
import pytest

class MockUserRegisterController:
    def register_user(self, username: str, password: str):
        return {"some": "thing"}

def test_register_user_view():
    view = UserRegisterView(MockUserRegisterController())

    body = {
        "username": "Jhon",
        "password": "123"
    }

    request = HttpRequest(body=body)
    response = view.handle(request)

    assert isinstance(response, HttpResponse)
    assert response.body == {"data": {"some": "thing"}}
    assert response.status_code == 201

def test_register_user_view_with_validation_error():
    view = UserRegisterView(MockUserRegisterController())

    body = {
        "order_description": "Mouse"
    }

    request = HttpRequest(body=body)
    with pytest.raises(Exception):
        view.handle(request)
