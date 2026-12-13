from project.decoration.base_decoration import BaseDecoration


class Ornament(BaseDecoration):
    COMFORT: int = 1
    PRICE: float = 5

    def __init__(self):
        super().__init__(comfort=self.COMFORT, price=self.PRICE)

    @property
    def price(self):
        return self.PRICE
