from math import floor

from project.hardware.hardware import Hardware


class HeavyHardware(Hardware):
    CLASS_TYPE = "Heavy"

    def __init__(self, name: str, capacity: int, memory: int):
        super().__init__(name, self.CLASS_TYPE, capacity * 2, floor(memory * 0.75))
