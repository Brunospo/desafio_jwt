from src.models.settings.connection import db_connection_handler
from src.models.repositories.user_repository import UserRepository
from src.controllers.user_login import LoginUser
from src.views.user_login_view import UserLoginView

def user_login_composer():
    user_model = UserRepository(db_connection_handler)
    controller = LoginUser(user_model)
    view = UserLoginView(controller)

    return view
