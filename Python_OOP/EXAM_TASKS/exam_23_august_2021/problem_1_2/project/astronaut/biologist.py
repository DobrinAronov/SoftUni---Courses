from project.astronaut.astronaut import Astronaut


class Biologist(Astronaut):
    INITIAL_OXYGEN = 70

    def __init__(self, name: str) -> None:
        super().__init__(name, self.INITIAL_OXYGEN)

    @property
    def get_type(self) -> str:
        return "Biologist"

    def breathe(self) -> None:
        self.oxygen -= 5