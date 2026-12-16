from project.supply.supply import Supply


class Food(Supply):
    ENERGY = 25

    def __init__(self, name: str, energy: int = ENERGY):
        super().__init__(name, energy)

    @property
    def supply_type(self):
        return "Food"
