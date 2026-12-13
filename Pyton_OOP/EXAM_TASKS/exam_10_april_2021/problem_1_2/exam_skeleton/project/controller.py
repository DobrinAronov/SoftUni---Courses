from project.aquarium.freshwater_aquarium import FreshwaterAquarium
from project.aquarium.saltwater_aquarium import SaltwaterAquarium
from project.decoration.decoration_repository import DecorationRepository
from project.decoration.ornament import Ornament
from project.decoration.plant import Plant
from project.fish.freshwater_fish import FreshwaterFish
from project.fish.saltwater_fish import SaltwaterFish


class Controller:
    def __init__(self):
        self.decorations_repository: DecorationRepository = DecorationRepository()
        self.aquariums: list = []

    def add_aquarium(self, aquarium_type: str, aquarium_name: str) -> str:
        aquarium_class = {"FreshwaterAquarium": FreshwaterAquarium, "SaltwaterAquarium": SaltwaterAquarium}.get(
            aquarium_type)
        if aquarium_class is None:
            return "Invalid aquarium type."

        new_aquarium = aquarium_class(aquarium_name)
        self.aquariums.append(new_aquarium)
        return f"Successfully added {aquarium_type}."

    def add_decoration(self, decoration_type: str) -> str:
        decoration_class = {"Ornament": Ornament, "Plant": Plant}.get(decoration_type)
        if decoration_class is None:
            return "Invalid decoration type."

        new_decoration = decoration_class()
        self.decorations_repository.add(new_decoration)
        return f"Successfully added {decoration_type}."

    def insert_decoration(self, aquarium_name: str, decoration_type: str):
        aquarium = self.find_object_by_name(aquarium_name, self.aquariums)
        if aquarium is None:
            return None

        decoration = self.decorations_repository.find_by_type(decoration_type)
        if decoration == "None":
            return f"There isn't a decoration of type {decoration_type}."

        aquarium.add_decoration(decoration)
        self.decorations_repository.remove(decoration)
        return f"Successfully added {decoration_type} to {aquarium_name}."

    def add_fish(self, aquarium_name: str, fish_type: str, fish_name: str, fish_species: str,
                 price: float) -> str | None:
        aquarium = self.find_object_by_name(aquarium_name, self.aquariums)
        if aquarium is None:
            return None

        fish_class = {"FreshwaterFish": FreshwaterFish, "SaltwaterFish": SaltwaterFish}.get(fish_type)
        if fish_class is None:
            return f"There isn't a fish of type {fish_type}."

        aquarium_type = aquarium.__class__.__name__
        if not (aquarium_type == "FreshwaterAquarium" and fish_type == "FreshwaterFish" or\
            aquarium_type == "SaltwaterAquarium" and fish_type == "SaltwaterFish"):
            return "Water not suitable."

        new_fish = fish_class(fish_name, fish_species, price)
        return aquarium.add_fish(new_fish)

    def feed_fish(self, aquarium_name: str) -> str | None:
        aquarium = self.find_object_by_name(aquarium_name, self.aquariums)
        if aquarium is None:
            return None

        aquarium.feed()
        return f"Fish fed: {len(aquarium.fish)}"

    def calculate_value(self, aquarium_name: str) -> str | None:
        aquarium = self.find_object_by_name(aquarium_name, self.aquariums)
        if aquarium is None:
            return None

        total_fish_price = sum(f.price for f in aquarium.fish)
        total_decoration_price = sum(d.price for d in aquarium.decorations)
        aquarium_value = total_fish_price + total_decoration_price

        return f"The value of Aquarium {aquarium.name} is {aquarium_value:.2f}."

    def report(self) -> str:
        output = []
        for aquarium in self.aquariums:
            output.append(str(aquarium))

        return '\n'.join(output)

    # Help method
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)
