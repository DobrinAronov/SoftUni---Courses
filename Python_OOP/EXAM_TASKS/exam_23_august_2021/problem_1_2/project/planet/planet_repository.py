from project.planet.planet import Planet


class PlanetRepository:
    def __init__(self):
        self.planets: list[Planet] = []

    def add(self, planet: Planet) -> None:
        self.planets.append(planet)

    def remove(self, planet: Planet) -> None:
        if planet in self.planets:
            self.planets.remove(planet)

    def find_by_name(self, name: str) -> Planet | None:
        return next((p for p in self.planets if p.name == name), None)