from abc import ABC, abstractmethod

from project.baked_food.baked_food import BakedFood
from project.drink.drink import Drink


class Table(ABC):
    TABLE_NUMBER_RANGE: range

    def __init__(self, table_number: int, capacity: int):
        self.table_number = table_number
        self.capacity = capacity
        self.food_orders: list[BakedFood] = []
        self.drink_orders: list[Drink] = []
        self.number_of_people: int = 0
        self.is_reserved: bool = False

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value <= 0:
            raise ValueError("Capacity has to be greater than 0!")
        self.__capacity = value

    @property
    @abstractmethod
    def table_range(self):
        return self.TABLE_NUMBER_RANGE

    def reserve(self, number_of_people: int) -> None:
        if self.capacity >= number_of_people:
            self.is_reserved = True
            self.number_of_people = number_of_people

    def order_food(self, baked_food: BakedFood) -> None:
        self.food_orders.append(baked_food)

    def order_drink(self, drink: Drink) -> None:
        self.drink_orders.append(drink)

    def get_bill(self) -> float:
        bill = sum(f.price for f in self.food_orders)
        bill += sum(d.price for d in self.drink_orders)
        return bill

    def clear(self) -> None:
        self.food_orders.clear()
        self.drink_orders.clear()
        self.number_of_people = 0
        self.is_reserved = False

    def free_table_info(self) -> str | None:
        if self.is_reserved:
            return None

        output = [
            f"Table: {self.table_number}",
            f"Type: {self.__class__.__name__}",
            f"Capacity: {self.capacity}"
        ]

        return '\n'.join(output)
