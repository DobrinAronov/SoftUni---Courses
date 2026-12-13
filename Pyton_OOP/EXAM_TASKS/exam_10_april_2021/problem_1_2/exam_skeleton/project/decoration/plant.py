from project.decoration.base_decoration import BaseDecoration


class Plant(BaseDecoration):
    COMFORT: int = 5
    PRICE: float = 10

    def __init__(self):
        super().__init__(comfort=self.COMFORT, price=self.PRICE)

    @property
    def price(self):
        return self.PRICE
