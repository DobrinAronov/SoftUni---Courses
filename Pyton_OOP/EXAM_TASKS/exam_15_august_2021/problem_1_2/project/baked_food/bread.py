from project.baked_food.baked_food import BakedFood


class Bread(BakedFood):
    INITIAL_PORTION = 200

    def __init__(self, name: str, price: float):
        super().__init__(name, self.INITIAL_PORTION, price)

    @property
    def initial_portion(self):
        return self.INITIAL_PORTION