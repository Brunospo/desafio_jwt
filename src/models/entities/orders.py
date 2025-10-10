from src.models.settings.base import Base

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship

class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_description = Column(String, nullable= False)
    user_id = Column(String, ForeignKey('users.id'), nullable= False)
    order_date = Column(DateTime, default=datetime.now, nullable=False)

    user = relationship("User", back_populates="orders")
