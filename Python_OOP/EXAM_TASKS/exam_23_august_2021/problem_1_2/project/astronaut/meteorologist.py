from project.astronaut.astronaut import Astronaut


class Meteorologist(Astronaut):
    INITIAL_OXYGEN = 90

    def __init__(self, name: str) -> None:
        super().__init__(name, self.INITIAL_OXYGEN)

    @property
    def get_type(self) -> str:
        return "Meteorologist"

    def breathe(self) -> None:
        self.oxygen -= 15