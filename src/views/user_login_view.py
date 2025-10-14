from src.views.interfaces.view_interface import ViewInterface
from src.controllers.interfaces.user_login import UserLoginInterface
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.errors.types.http_bad_request import HttpBadRequestError

class UserLoginView(ViewInterface):
    def __init__(self, user_login_controller: UserLoginInterface) -> None:
        self.__user_login_controller = user_login_controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        username = http_request.body.get('username')
        password = http_request.body.get('password')

        self.__validate_inputs(username, password)

        response = self.__user_login_controller.login_user(username, password)

        return HttpResponse(body={"data": response}, status_code=200)

    def __validate_inputs(self, username: any, password: any) -> None:
        if (
            not password
            or not username
            or not isinstance(username, str)
            or not isinstance(password, str)
        ): raise HttpBadRequestError("Invalid Input")    
    