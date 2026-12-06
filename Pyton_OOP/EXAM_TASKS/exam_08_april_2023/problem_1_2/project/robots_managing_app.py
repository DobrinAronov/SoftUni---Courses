from project.robots.base_robot import BaseRobot
from project.robots.female_robot import FemaleRobot
from project.robots.male_robot import MaleRobot
from project.services.base_service import BaseService
from project.services.main_service import MainService
from project.services.secondary_service import SecondaryService


class RobotsManagingApp:
    def __init__(self):
        self.robots: list[BaseRobot] = []
        self.services: list[BaseService] = []

    def add_service(self, service_type: str, name: str) -> str:
        service_class = {"MainService": MainService, "SecondaryService": SecondaryService}.get(service_type)

        if service_class is None:
            raise Exception("Invalid service type!")

        new_service = service_class(name)
        self.services.append(new_service)
        return f"{service_type} is successfully added."

    def add_robot(self, robot_type: str, name: str, kind: str, price: float) -> str:
        robot_class = {"MaleRobot": MaleRobot, "FemaleRobot": FemaleRobot}.get(robot_type)

        if robot_class is None:
            raise Exception("Invalid robot type!")

        new_robot = robot_class(name, kind, price)
        self.robots.append(new_robot)
        return f"{robot_type} is successfully added."

    def add_robot_to_service(self, robot_name: str, service_name: str) -> str:
        robot = self.find_object_by_name(robot_name, self.robots)
        service = self.find_object_by_name(service_name, self.services)

        if robot.ROBOT_TYPE != service.POSSIBLE_ROBOTS_TYPE:
            return "Unsuitable service."

        if len(service.robots) >= service.capacity:
            raise Exception("Not enough capacity for this robot!")

        self.robots.remove(robot)
        service.robots.append(robot)
        return f"Successfully added {robot_name} to {service_name}."

    def remove_robot_from_service(self, robot_name: str, service_name: str) -> str:
        service = self.find_object_by_name(service_name, self.services)
        found_robot = self.find_object_by_name(robot_name, service.robots)

        if found_robot is None:
            raise Exception("No such robot in this service!")

        service.robots.remove(found_robot)
        self.robots.append(found_robot)
        return f"Successfully removed {robot_name} from {service_name}."

    def feed_all_robots_from_service(self, service_name: str) -> str:
        service = self.find_object_by_name(service_name, self.services)

        for robot in service.robots:
            robot.eating()

        return f"Robots fed: {len(service.robots)}."

    def service_price(self, service_name: str) -> str:
        service = self.find_object_by_name(service_name, self.services)

        total_price = sum(r.price for r in service.robots)
        return f"The value of service {service_name} is {total_price:.2f}."

    def __str__(self) -> str:
        output = []

        for service in self.services:
            output.append(service.details())

        return '\n'.join(output)

    # Help method
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)
