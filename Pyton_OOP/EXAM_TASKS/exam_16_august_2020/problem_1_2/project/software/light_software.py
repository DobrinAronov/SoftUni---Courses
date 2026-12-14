from math import floor

from project.software.software import Software


class LightSoftware(Software):
    CLASS_TYPE = "Light"

    def __init__(self, name: str, capacity_consumption: int, memory_consumption: int):
        super().__init__(name, self.CLASS_TYPE, floor(capacity_consumption * 1.5), floor(memory_consumption * 0.5))