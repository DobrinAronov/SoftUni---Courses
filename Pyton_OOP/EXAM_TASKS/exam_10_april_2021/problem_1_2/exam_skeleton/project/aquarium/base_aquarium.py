from abc import ABC, abstractmethod

from project.decoration.base_decoration import BaseDecoration
from project.fish.base_fish import BaseFish


class BaseAquarium(ABC):
    CAPACITY: int

    def __init__(self, name: str, capacity: int):
        self.name = name
        self._capacity = capacity
        self.decorations: list[BaseDecoration] = []
        self.fish: list[BaseFish] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if value == "":
            raise ValueError("Aquarium name cannot be an empty string.")
        self.__name = value

    @property
    @abstractmethod
    def capacity(self):
        pass

    def calculate_comfort(self) -> int:
        return sum(d.comfort for d in self.decorations)

    def add_fish(self, fish) -> str:
        if len(self.fish) >= self.capacity:
            return "Not enough capacity."

        self.fish.append(fish)
        return f"Successfully added {fish.__class__.__name__} to {self.name}."

    def remove_fish(self, fish) -> None:
        if fish in self.fish:
            self.fish.remove(fish)

    def add_decoration(self, decoration) -> None:
        self.decorations.append(decoration)

    def feed(self) -> None:
        for fish in self.fish:
            fish.eat()

    def __str__(self) -> str:
        output = [f"{self.name}:"]

        if not self.fish:
            output.append("Fish: none")
        else:
            output.append(f"Fish: {' '.join(f.name for f in self.fish)}")

        output.append(f"Decorations: {len(self.decorations)}")
        output.append(f"Comfort: {self.calculate_comfort()}")

        return '\n'.join(output)
