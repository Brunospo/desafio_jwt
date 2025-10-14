from src.views.interfaces.view_interface import ViewInterface
from src.controllers.interfaces.create_order import CreateOrderInterface
from src.views.http_types.http_response import HttpResponse
from src.views.http_types.http_request import HttpRequest
from src.errors.types.http_bad_request import HttpBadRequestError

class CreateOrderView(ViewInterface):
    def __init__(self, create_order_controller: CreateOrderInterface) -> None:
        self.__create_order_controller = create_order_controller

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        order_description = http_request.body.get('order_description')
        username = http_request.params.get('username')

        self.__validate_inputs(order_description, username)
        response = self.__create_order_controller.create_order(username, order_description)

        return HttpResponse(body= {"data": response}, status_code=201)
    
    def __validate_inputs(self, order_description: any, username: any) -> None:
        if (
            not order_description
            or not username
            or not isinstance(order_description, str)
        ): raise HttpBadRequestError("Invalid Input")
