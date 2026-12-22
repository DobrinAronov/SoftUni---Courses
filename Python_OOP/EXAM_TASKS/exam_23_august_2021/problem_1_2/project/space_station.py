from collections import deque
from project.astronaut.astronaut_repository import AstronautRepository
from project.astronaut.biologist import Biologist
from project.astronaut.geodesist import Geodesist
from project.astronaut.meteorologist import Meteorologist
from project.planet.planet import Planet
from project.planet.planet_repository import PlanetRepository


class SpaceStation:
    def __init__(self):
        self.planet_repository: PlanetRepository = PlanetRepository()
        self.astronaut_repository: AstronautRepository = AstronautRepository()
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

        astronauts_in_mission = [a for a in self.astronaut_repository.astronauts if a.oxygen > 30]
        if not astronauts_in_mission:
            raise Exception("You need at least one astronaut to explore the planet!")

        astronauts_in_mission = deque(sorted(astronauts_in_mission, key=lambda a: -a.oxygen)[:5])

        number_landed_astronaut = 0
        while astronauts_in_mission and planet.items:

            landed_astronaut = astronauts_in_mission[0]
            number_landed_astronaut += 1

            while True:
                if not planet.items:
                    break

                if landed_astronaut.oxygen <= 0:
                    astronauts_in_mission.popleft()
                    break

                found_item = planet.items.pop()
                landed_astronaut.backpack.append(found_item)
                landed_astronaut.breathe()

        if planet.items:
            self.unsuccessful_mission += 1
            return "Mission is not completed."

        self.successful_mission += 1
        return f"Planet: {planet_name} was explored. {number_landed_astronaut} astronauts participated in collecting items."

    def report(self) -> str:
        output = [
            f"{self.successful_mission} successful missions!",
            f"{self.unsuccessful_mission} missions were not completed!",
            "Astronauts' info:"
        ]

        for astronaut in self.astronaut_repository.astronauts:
            output.append(str(astronaut))

        return "\n".join(output)
