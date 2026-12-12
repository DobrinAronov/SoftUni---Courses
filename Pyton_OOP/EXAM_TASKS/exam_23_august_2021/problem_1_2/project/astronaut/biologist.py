from project.astronaut.astronaut import Astronaut


class Biologist(Astronaut):
    INITIAL_OXYGEN = 70
    DECREASE_OXYGEN_UNITS = 5

    def __init__(self, name: str, oxygen: int=INITIAL_OXYGEN):
        super().__init__(name, oxygen)

    def breathe(self):
        self.oxygen -= self.DECREASE_OXYGEN_UNITS
