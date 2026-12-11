from abc import ABC, abstractmethod


class Car(ABC):
    CAR_TYPE: str
    MIN_SPEED: int
    MAX_SPEED: int

    def __init__(self, model: str, speed_limit: int):
        self.model = model
        self.speed_limit = speed_limit
        self.is_taken: bool = False

    @property
    @abstractmethod
    def speed_range(self):
        return range(self.MIN_SPEED, self.MAX_SPEED + 1)

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, value):
        if len(value) < 4:
            raise ValueError(f"Model {value} is less than 4 symbols!")
        self.__model = value

    @property
    def speed_limit(self):
        return self.__speed_limit

    @speed_limit.setter
    def speed_limit(self, value):
        if value not in self.speed_range:
            raise ValueError(f"Invalid speed limit! Must be between"
                             f" {self.MIN_SPEED} and {self.MAX_SPEED}!")
        self.__speed_limit = value
