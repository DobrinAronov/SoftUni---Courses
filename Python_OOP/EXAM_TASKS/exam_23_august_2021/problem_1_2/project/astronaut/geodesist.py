from project.astronaut.astronaut import Astronaut


class Geodesist(Astronaut):
    INITIAL_OXYGEN = 50

    def __init__(self, name: str) -> None:
        super().__init__(name, self.INITIAL_OXYGEN)

    @property
    def get_type(self) -> str:
        return "Geodesist"
