from abc import ABC, abstractmethod

class OrderRepositoryInterface(ABC):
    @abstractmethod
    def create_order(self, order_description: str, user_id: int) -> None:
        pass
