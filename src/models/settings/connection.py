from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.engine import Engine

import os

class DbConnectionHandler:
    def __init__(self) -> None:
        self.__database_url = os.getenv("DATABASE_URL")
        self.__engine = None
        self.session: Session = None

    def connect_to_db(self) -> None:
        self.__engine = create_engine(self.__database_url)
    
    def get_engine(self) -> Engine:
        return self.__engine
    
    def __enter__(self):
        session_maker = sessionmaker()
        self.session = session_maker(bind=self.__engine)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.session.close()

db_connection_handler = DbConnectionHandler()
