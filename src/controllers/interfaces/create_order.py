from abc import ABC, abstractmethod

class CreateOrderInterface(ABC):
    @abstractmethod
    def create_order(self, username: str, order_description: str) -> dict:
        pass
    