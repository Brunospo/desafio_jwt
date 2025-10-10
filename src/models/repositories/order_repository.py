from src.models.settings.connection import DbConnectionHandler
from src.models.entities.orders import Order
from src.models.interfaces.order_interface import OrderRepositoryInterface

class OrderRepository(OrderRepositoryInterface):
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection
    
    def create_order(self, order_description: str, user_id: int) -> None:
        with self.__db_connection as database:
            try:
                order = Order(order_description = order_description, user_id = user_id)
                database.session.add(order)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
            