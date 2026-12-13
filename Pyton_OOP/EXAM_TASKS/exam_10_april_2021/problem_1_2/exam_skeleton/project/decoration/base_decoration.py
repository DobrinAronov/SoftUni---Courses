from abc import ABC, abstractmethod


class BaseDecoration(ABC):
    COMFORT: int
    PRICE: float

    def __init__(self, comfort: int, price: float):
        self.comfort = comfort
        self._price = price

    @property
    @abstractmethod
    def price(self):
        pass
