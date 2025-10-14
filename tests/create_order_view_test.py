import sys
sys.path.append('../')

from src.views.create_order_view import CreateOrderView
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
import pytest

class MockCreateOrderController:
    def create_order(self, username: str, order_description: str):
        return {"some": "thing"}

def test_create_order_view():
    view = CreateOrderView(MockCreateOrderController())

    body = {
        "order_description": "Mouse"
    }
    params = {
        'username': 'jhon'
    }

    request = HttpRequest(body=body, params=params)
    response = view.handle(request)

    assert isinstance(response, HttpResponse)
    assert response.body == {"data": {"some": "thing"}}
    assert response.status_code == 201

def test_create_order_view_with_validation_error():
    view = CreateOrderView(MockCreateOrderController())

    body = {
        "order_description": "Mouse"
    }

    request = HttpRequest(body=body)
    with pytest.raises(Exception):
        view.handle(request)
