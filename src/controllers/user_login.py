from src.controllers.interfaces.user_login import UserLoginInterface
from src.models.entities.users import User
from src.models.interfaces.user_interface import UserRepositoryInterface
from src.drivers.password_handler import PasswordHandler
from src.drivers.jwt_handler import JwtHandler
from src.errors.types.http_bad_request import HttpBadRequestError
from src.errors.types.http_not_found import HttpNotFoundError

class LoginUser(UserLoginInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        self.__user_repository = user_repository
        self.__password_handler = PasswordHandler()
        self.__jwt_handler = JwtHandler()
    
    def login_user(self, username: str, password: str) -> dict:
        user = self.__find_user(username)

        hashed_password = user.password

        self.__verify_correct_password(password, hashed_password)

        jwt_token = self.__create_jwt_token(username)

        response = self.__format_response(username, jwt_token)
        return response

    def __find_user(self, username: str) -> User:
        user = self.__user_repository.find_user_by_username(username)

        if not user:
            raise HttpNotFoundError("User not found")
        
        return user
    
    def __verify_correct_password(self, password: str, hashed_password: str) -> None:
        is_correct_password = self.__password_handler.decrypt_password(password, hashed_password)

        if not is_correct_password:
            raise HttpBadRequestError("Wrong password")
        
    def __create_jwt_token(self, username: str) -> str:
        payload = {"username": username}
        token = self.__jwt_handler.create_jwt_token(payload)

        return token
    
    def __format_response(self, username: str, token: str) -> dict:
        return {
            "access": True,
            "username": username,
            "token": token
        }
