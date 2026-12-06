from project.services.base_service import BaseService


class MainService(BaseService):
    CAPACITY = 30
    TYPE_SERVICE = "MainService"
    POSSIBLE_ROBOTS_TYPE = "MaleRobot"

    def __init__(self, name: str):
        super().__init__(name, capacity=self.CAPACITY)

    def details(self):
        output = [f"{self.name} Main Service:"]

        if not self.robots:
            output.append("Robots: none")
        else:
            output.append(f"Robots: {' '.join(r.name for r in self.robots)}")

        return '\n'.join(output)

