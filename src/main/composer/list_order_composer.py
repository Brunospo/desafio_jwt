from src.models.settings.connection import db_connection_handler
from src.models.repositories.user_repository import UserRepository
from src.controllers.list_order import ListOrder
from src.views.list_order_view import ListOrderView

def list_order_composer():
    order_model = UserRepository(db_connection_handler)
    controller = ListOrder(order_model)
    view = ListOrderView(controller)

    return view
