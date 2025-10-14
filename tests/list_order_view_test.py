import sys
sys.path.append('../')

from src.views.list_order_view import ListOrderView
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
import pytest

class MockListOrderController:
    def list_order(self, username: str):
        return {"some": "thing"}

def test_list_order_view():
    view = ListOrderView(MockListOrderController())

    params = {
        'username': 'jhon'
    }

    request = HttpRequest(params=params)
    response = view.handle(request)

    assert isinstance(response, HttpResponse)
    assert response.body == {"data": {"some": "thing"}}
    assert response.status_code == 200

def test_list_order_view_with_validation_error():
    view = ListOrderView(MockListOrderController())

    body = {
        "order_description": "Mouse"
    }

    request = HttpRequest(body=body)
    with pytest.raises(Exception):
        view.handle(request)
