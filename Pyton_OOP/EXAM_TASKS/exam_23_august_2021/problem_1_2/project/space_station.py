from collections import deque
from project.astronaut.biologist import Biologist
from project.astronaut.geodesist import Geodesist
from project.astronaut.meteorologist import Meteorologist
from project.planet.planet import Planet
from project.planet.planet_repository import PlanetRepository

from project.astronaut.astronaut_repository import AstronautRepository


class SpaceStation:
    def __init__(self):
        self.planet_repository = PlanetRepository()
        self.astronaut_repository = AstronautRepository()
        self.successful_mission = 0
        self.unsuccessful_mission = 0

    def add_astronaut(self, astronaut_type: str, name: str) -> str:
        astronaut_class = {"Biologist": Biologist,
                           "Geodesist": Geodesist,
                           "Meteorologist": Meteorologist
                           }.get(astronaut_type)

        if astronaut_class is None:
            raise Exception("Astronaut type is not valid!")

        astronaut = self.astronaut_repository.find_by_name(name)
        if astronaut:
            return f"{astronaut.name} is already added."

        new_astronaut = astronaut_class(name)
        self.astronaut_repository.add(new_astronaut)
        return f"Successfully added {astronaut_type}: {new_astronaut.name}."

    def add_planet(self, name: str, items: str) -> str:
        planet = self.planet_repository.find_by_name(name)
        if planet:
            return f"{planet.name} is already added."

        new_planet = Planet(name)
        new_planet.items = items.split(', ')
        self.planet_repository.add(new_planet)
        return f"Successfully added Planet: {new_planet.name}."

    def retire_astronaut(self, name: str) -> str:
        astronaut = self.astronaut_repository.find_by_name(name)
        if astronaut is None:
            raise Exception(f"Astronaut {name} doesn't exist!")

        self.astronaut_repository.remove(astronaut)
        return f"Astronaut {name} was retired!"

    def recharge_oxygen(self) -> None:
        for astronaut in self.astronaut_repository.astronauts:
            astronaut.oxygen += 10

    def send_on_mission(self, planet_name: str) -> str:
        planet = self.planet_repository.find_by_name(planet_name)
        if planet is None:
            raise Exception("Invalid planet name!")

        astronauts_oxygen_over_thirty = [a for a in self.astronaut_repository.astronauts if a.oxygen > 30]
        if not astronauts_oxygen_over_thirty:
            raise Exception("You need at least one astronaut to explore the planet!")

        astronauts_in_mission = sorted(astronauts_oxygen_over_thirty, key=lambda a: -a.oxygen)[:5]
        astronauts_in_mission = deque(astronauts_in_mission)
        number_landed_astronauts = 0

        while planet.items and astronauts_in_mission:

            current_astronauts = astronauts_in_mission[0]
            number_landed_astronauts += 1

            while True:
                if not planet.items:
                    break

                if current_astronauts.oxygen <= 0:
                    astronauts_in_mission.popleft()
                    break

                found_item = planet.items.pop()
                current_astronauts.breathe()
                current_astronauts.backpack.append(found_item)

        if planet.items:
            self.unsuccessful_mission += 1
            return "Mission is not completed."

        self.successful_mission += 1
        return f"Planet: {planet_name} was explored. {number_landed_astronauts} astronauts participated in collecting items."

    def report(self):
        output = [
            f"{self.successful_mission} successful missions!",
            f"{self.unsuccessful_mission} missions were not completed!",
            "Astronauts' info:"
        ]

        for astronaut in self.astronaut_repository.astronauts:
            output.append(f"Name: {astronaut.name}")
            output.append(f"Oxygen: {astronaut.oxygen}")
            if not astronaut.backpack:
                output.append('Backpack items: none')
            else:
                output.append(f"Backpack items: {', '.join(astronaut.backpack)}")

        return '\n'.join(output)
