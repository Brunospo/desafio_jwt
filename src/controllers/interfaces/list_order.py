from abc import ABC, abstractmethod

class ListOrderInterface(ABC):
    @abstractmethod
    def list_order(self, username: str) -> dict:
        pass
    