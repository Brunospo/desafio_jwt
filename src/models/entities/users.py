from src.models.settings.base import Base

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from src.models.entities.orders import Order

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, nullable= False)
    password = Column(String, nullable= False)

    orders = relationship("Order", back_populates="user")
