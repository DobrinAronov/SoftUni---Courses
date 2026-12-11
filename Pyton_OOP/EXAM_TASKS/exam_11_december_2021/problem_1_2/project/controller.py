from project.car.car import Car
from project.car.muscle_car import MuscleCar
from project.car.sports_car import SportsCar
from project.driver import Driver
from project.race import Race


class Controller:
    def __init__(self):
        self.cars: list[Car] = []
        self.drivers: list[Driver] = []
        self.races: list[Race] = []

    def create_car(self, car_type: str, model: str, speed_limit: int) -> str | None:
        car_class = {"MuscleCar": MuscleCar, "SportsCar": SportsCar}.get(car_type)
        if car_class is None:
            return None

        car = self.find_car_by_model(model, self.cars)
        if car:
            raise Exception(f"Car {model} is already created!")

        new_car = car_class(model, speed_limit)
        self.cars.append(new_car)
        return f"{car_type} {model} is created."

    def create_driver(self, driver_name: str):
        driver = self.find_object_by_name(driver_name, self.drivers)
        if driver:
            raise Exception(f"Driver {driver_name} is already created!")

        new_driver = Driver(driver_name)
        self.drivers.append(new_driver)
        return f"Driver {driver_name} is created."

    def create_race(self, race_name: str) -> str:
        race = self.find_object_by_name(race_name, self.races)
        if race:
            raise Exception(f"Race {race_name} is already created!")

        new_race = Race(race_name)
        self.races.append(new_race)
        return f"Race {race_name} is created."

    def add_car_to_driver(self, driver_name: str, car_type: str) -> str:
        driver = self.find_object_by_name(driver_name, self.drivers)
        if driver is None:
            raise Exception(f"Driver {driver_name} could not be found!")

        found_car = next((c for c in reversed(self.cars) if c.CAR_TYPE == car_type and not c.is_taken), None)
        if found_car is None:
            raise Exception(f"Car {car_type} could not be found!")

        if driver.car:
            old_car = driver.car
            old_car.is_taken = False
            old_model = old_car.model

            driver.car = found_car
            found_car.is_taken = True
            return f"Driver {driver_name} changed his car from {old_model} to {found_car.model}."

        driver.car = found_car
        found_car.is_taken = True
        return f"Driver {driver_name} chose the car {found_car.model}."

    def add_driver_to_race(self, race_name: str, driver_name: str) -> str:
        found_race = self.find_object_by_name(race_name, self.races)
        if found_race is None:
            raise Exception(f"Race {race_name} could not be found!")

        found_driver = self.find_object_by_name(driver_name, self.drivers)
        if found_driver is None:
            raise Exception(f"Driver {driver_name} could not be found!")

        if found_driver.car is None:
            raise Exception(f"Driver {driver_name} could not participate in the race!")

        if found_driver in found_race.drivers:
            return f"Driver {driver_name} is already added in {race_name} race."

        found_race.drivers.append(found_driver)
        return f"Driver {driver_name} added in {race_name} race."

    def start_race(self, race_name: str) -> str:
        found_race = self.find_object_by_name(race_name, self.races)
        if found_race is None:
            raise Exception(f"Race {race_name} could not be found!")

        if len(found_race.drivers) < 3:
            raise Exception(f"Race {race_name} cannot start with less than 3 participants!")

        fastest_tree_drivers = sorted(found_race.drivers, key=lambda d: -d.car.speed_limit)[:3]

        output = []
        for driver in fastest_tree_drivers:
            driver.number_of_wins += 1
            output.append(f"Driver {driver.name} wins the {race_name} race with a speed of {driver.car.speed_limit}.")

        return '\n'.join(output)

    @staticmethod
    def find_car_by_model(given_model, collections):
        return next((c for c in collections if c.model == given_model), None)

    @staticmethod
    def find_object_by_name(given_name, collections):
        return next((o for o in collections if o.name == given_name), None)
