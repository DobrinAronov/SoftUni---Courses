from project.divers.base_diver import BaseDiver


class ScubaDiver(BaseDiver):
    DIVER_TYPE = "ScubaDiver"
    INITIAL_OXYGEN_LEVEL = 540

    def __init__(self, name: str):
        super().__init__(name, self.INITIAL_OXYGEN_LEVEL)

    def miss(self, time_to_catch: int) -> None:
        if self.oxygen_level <= time_to_catch * 0.3:
            self.oxygen_level = 0
            self.has_health_issue = True
        else:
            self.oxygen_level -= time_to_catch * 0.3

        if isinstance(self.oxygen_level, float):
            self.oxygen_level = round(self.oxygen_level)