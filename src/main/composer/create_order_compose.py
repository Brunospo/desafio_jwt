from src.models.settings.connection import db_connection_handler
from src.models.repositories.order_repository import OrderRepository
from src.models.repositories.user_repository import UserRepository
from src.controllers.create_order import CreateOrder
from src.views.create_order_view import CreateOrderView

def create_order_composer():
    order_model = OrderRepository(db_connection_handler)
    user_model = UserRepository(db_connection_handler)
    controller = CreateOrder(order_model, user_model)
    view = CreateOrderView(controller)

    return view
