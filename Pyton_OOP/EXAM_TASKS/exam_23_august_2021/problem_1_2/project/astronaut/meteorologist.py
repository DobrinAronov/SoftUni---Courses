from project.astronaut.astronaut import Astronaut


class Meteorologist(Astronaut):
    INITIAL_OXYGEN = 90
    DECREASE_OXYGEN_UNITS = 15

    def __init__(self, name: str, oxygen: int = INITIAL_OXYGEN):
        super().__init__(name, oxygen)

    def breathe(self):
        self.oxygen -= self.DECREASE_OXYGEN_UNITS