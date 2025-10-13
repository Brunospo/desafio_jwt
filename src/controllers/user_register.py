from src.models.interfaces.user_interface import UserRepositoryInterface
from src.drivers.password_handler import PasswordHandler
from .interfaces.user_register import UserRegisterInterface
from src.errors.types.http_bad_request import HttpBadRequestError

class UserRegister(UserRegisterInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        self.__user_repository = user_repository
        self.__password_handler = PasswordHandler()

    def register_user(self, username: str, password: str) -> dict:
        self.__verify_exists_user(username)
        
        hashed_password = self.__encrypt_password(password)
        self.__register_new_user(username, hashed_password)

        response = self.__format_response(username)
        return response
    
    def __verify_exists_user(self, username: str) -> None:
        user = self.__user_repository.find_user_by_username(username)

        if user:
            raise HttpBadRequestError('User already registered')
    
    def __encrypt_password(self, password: str) -> str:
        hashed_password = self.__password_handler.encrypt_password(password)
        return hashed_password
    
    def __register_new_user(self, username: str, hashed_password: str) -> None:
        self.__user_repository.create_user(username, hashed_password)
    
    def __format_response(self, username: str) -> dict:
        return {
            "type": "User",
            "count": 1,
            "username": username
        }
    