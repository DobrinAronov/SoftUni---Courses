from project.horse_race import HorseRace
from project.horse_specification.appaloosa import Appaloosa
from project.horse_specification.horse import Horse
from project.horse_specification.thoroughbred import Thoroughbred
from project.jockey import Jockey


class HorseRaceApp:
    def __init__(self):
        self.horses: list[Horse] = []
        self.jockeys: list[Jockey] = []
        self.horse_races: list[HorseRace] = []

    def add_horse(self, horse_type: str, horse_name: str, horse_speed: int) -> str | None:
        horse_classes = {"Appaloosa": Appaloosa, "Thoroughbred": Thoroughbred}.get(horse_type)

        if horse_classes:
            found_horse = self.find_object_by_name(horse_name, self.horses)
            if found_horse:
                raise Exception(f"Horse {horse_name} has been already added!")

            new_horse = horse_classes(horse_name, horse_speed)
            self.horses.append(new_horse)
            return f"{horse_type} horse {horse_name} is added."

    def add_jockey(self, jockey_name: str, age: int) -> str:
        found_jokey = self.find_object_by_name(jockey_name, self.jockeys)
        if found_jokey:
            raise Exception(f"Jockey {jockey_name} has been already added!")

        new_jokey = Jockey(jockey_name, age)
        self.jockeys.append(new_jokey)
        return f"Jockey {jockey_name} is added."

    def create_horse_race(self, race_type: str) -> str:
        found_race = self.find_race_by_type(race_type, self.horse_races)
        if found_race:
            raise Exception(f"Race {race_type} has been already created!")

        new_race = HorseRace(race_type)
        self.horse_races.append(new_race)
        return f"Race {race_type} is created."

    def add_horse_to_jockey(self, jockey_name: str, horse_type: str) -> str:
        found_jokey = self.find_object_by_name(jockey_name, self.jockeys)
        if found_jokey is None:
            raise Exception(f"Jockey {jockey_name} could not be found!")

        found_horse = next((h for h in reversed(self.horses) if h.HORSE_TYPE == horse_type and not h.is_taken), None)
        if found_horse is None:
            raise Exception(f"Horse breed {horse_type} could not be found!")

        if found_jokey.horse:
            return f"Jockey {jockey_name} already has a horse."

        found_jokey.horse = found_horse
        found_horse.is_taken = True
        return f"Jockey {jockey_name} will ride the horse {found_horse.name}."

    def add_jockey_to_horse_race(self, race_type: str, jockey_name: str) -> str:
        found_race = self.find_race_by_type(race_type, self.horse_races)
        if found_race is None:
            raise Exception(f"Race {race_type} could not be found!")

        found_jokey = self.find_object_by_name(jockey_name, self.jockeys)
        if found_jokey is None:
            raise Exception(f"Jockey {jockey_name} could not be found!")

        if found_jokey.horse is None:
            raise Exception(f"Jockey {jockey_name} cannot race without a horse!")

        if found_jokey in found_race.jockeys:
            return f"Jockey {jockey_name} has been already added to the {race_type} race."

        found_race.jockeys.append(found_jokey)
        return f"Jockey {jockey_name} added to the {race_type} race."

    def start_horse_race(self, race_type: str):
        found_race = self.find_race_by_type(race_type, self.horse_races)
        if found_race is None:
            raise Exception(f"Race {race_type} could not be found!")

        if len(found_race.jockeys) < 2:
            raise Exception(f"Horse race {race_type} needs at least two participants!")

        winner = None
        max_speed = float('-inf')
        for jokey in found_race.jockeys:
            if jokey.horse.speed > max_speed:
                max_speed = jokey.horse.speed
                winner = jokey

        return f"The winner of the {race_type} race, with a speed of {max_speed}km/h is {winner.name}! Winner's horse: {winner.horse.name}."

    # Help methods
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)

    @staticmethod
    def find_race_by_type(given_type, collection):
        return next((r for r in collection if r.race_type == given_type), None)
