from src.views.interfaces.view_interface import ViewInterface
from src.controllers.interfaces.list_order import ListOrderInterface
from src.views.http_types.http_response import HttpResponse
from src.views.http_types.http_request import HttpRequest
from src.errors.types.http_bad_request import HttpBadRequestError

class ListOrderView(ViewInterface):
    def __init__(self, list_order_controller: ListOrderInterface) -> None:
        self.__list_order_controller = list_order_controller

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        username = http_request.params.get('username')

        self.__validate_inputs(username)
        response = self.__list_order_controller.list_order(username)

        return HttpResponse(body= {"data": response}, status_code=200)
    
    def __validate_inputs(self, username: any) -> None:
        if (
            not username
            or not isinstance(username, str)
        ): raise HttpBadRequestError("Invalid Input")
