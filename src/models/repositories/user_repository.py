from src.models.settings.connection import DbConnectionHandler
from src.models.entities.users import User
from src.models.interfaces.user_interface import UserRepositoryInterface
from sqlalchemy.orm.exc import NoResultFound
from sqlalchemy.orm import joinedload

class UserRepository(UserRepositoryInterface):
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection
    
    def create_user(self, username: str, password: str) -> None:
        with self.__db_connection as database:
            try:
                user = User(username = username, password = password)
                database.session.add(user)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception

    def find_user_by_username(self, username: str) -> User:
        with self.__db_connection as database:
            try:
                user = database.session.query(User).options(joinedload(User.orders)).filter_by(username=username).first()
                return user
            except NoResultFound:
                return None
            