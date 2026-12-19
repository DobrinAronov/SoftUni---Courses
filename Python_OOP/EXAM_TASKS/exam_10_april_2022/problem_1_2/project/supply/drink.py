from project.supply.supply import Supply


class Drink(Supply):
    ENERGY = 15

    def __init__(self, name: str, energy: int = ENERGY):
        super().__init__(name, energy)

    @property
    def supply_type(self):
        return "Drink"