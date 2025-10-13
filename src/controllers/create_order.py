from src.controllers.interfaces.create_order import CreateOrderInterface
from src.models.entities.users import User
from src.models.interfaces.order_interface import OrderRepositoryInterface
from src.models.interfaces.user_interface import UserRepositoryInterface
from src.errors.types.http_not_found import HttpNotFoundError

class CreateOrder(CreateOrderInterface):
    def __init__(self, order_repository: OrderRepositoryInterface, user_repository: UserRepositoryInterface) -> None:
        self.__order_repository = order_repository
        self.__user_repository = user_repository

    def create_order(self, username: str, order_description: str) -> dict:
        user = self.__find_user(username)

        user_id = user.id

        self.__register_new_order(order_description, user_id)

        response = self.__format_response(order_description)
        return response
    
    def __find_user(self, username: str) -> User:
        user = self.__user_repository.find_user_by_username(username)

        if not user:
            raise HttpNotFoundError("User not found")
        
        return user
    
    def __register_new_order(self, order_description: str, user_id: int) -> None:
        self.__order_repository.create_order(order_description, user_id)

    def __format_response(self, order_description: str) -> dict:
        return {
            "type": "Order",
            "count": 1,
            "order_description": order_description
        }
    