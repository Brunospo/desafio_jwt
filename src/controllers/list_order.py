from src.controllers.interfaces.list_order import ListOrderInterface
from src.models.interfaces.user_interface import UserRepositoryInterface
from src.models.entities.users import User
from src.errors.types.http_not_found import HttpNotFoundError

class ListOrder(ListOrderInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        self.__user_repository = user_repository
    
    def list_order(self, username: str) -> dict:
        user = self.__find_user(username)

        orders = self.__get_orders(user)

        response = self.__format_response(orders)
        return response

    def __get_orders(self, user: User) -> list:
        orders = [order.to_dict() for order in user.orders]
        return orders
    
    def __find_user(self, username: str) -> User:
        user = self.__user_repository.find_user_by_username(username)

        if not user:
            raise HttpNotFoundError("User not found")
        
        return user
    
    def __format_response(self, orders: list) -> dict:
        return {
            "type": "Order",
            "count": len(orders),
            "orders": orders
        }
    