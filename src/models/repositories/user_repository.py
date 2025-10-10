from src.models.settings.connection import DbConnectionHandler
from src.models.entities.users import User
from src.models.interfaces.user_interface import UserRepositoryInterface
from sqlalchemy.orm.exc import NoResultFound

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

    def find_user(self, user_id: int) -> User:
        with self.__db_connection as database:
            try:
                user = database.session.query(User).filter_by(id=user_id).first()
                return user
            except NoResultFound:
                return None
            