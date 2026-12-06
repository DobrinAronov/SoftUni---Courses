from project.services.base_service import BaseService


class SecondaryService(BaseService):
    CAPACITY = 15
    TYPE_SERVICE = "SecondaryService"
    POSSIBLE_ROBOTS_TYPE = "FemaleRobot"

    def __init__(self, name: str):
        super().__init__(name, capacity=self.CAPACITY)

    def details(self):
        output = [f"{self.name} Secondary Service:"]

        if not self.robots:
            output.append("Robots: none")
        else:
            output.append(f"Robots: {' '.join(r.name for r in self.robots)}")

        return '\n'.join(output)