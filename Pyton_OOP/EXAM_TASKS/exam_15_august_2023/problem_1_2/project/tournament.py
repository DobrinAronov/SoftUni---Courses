from project.equipment.base_equipment import BaseEquipment
from project.equipment.elbow_pad import ElbowPad
from project.equipment.knee_pad import KneePad
from project.teams.base_team import BaseTeam
from project.teams.indoor_team import IndoorTeam
from project.teams.outdoor_team import OutdoorTeam


class Tournament:
    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.equipment: list[BaseEquipment] = []
        self.teams: list[BaseTeam] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.isalnum():
            raise ValueError("Tournament name should contain letters and digits only!")
        self.__name = value

    def add_equipment(self, equipment_type: str) -> str:
        equipment_class = {"KneePad": KneePad, "ElbowPad": ElbowPad}.get(equipment_type)

        if equipment_class is None:
            raise Exception("Invalid equipment type!")

        new_equipment = equipment_class()
        self.equipment.append(new_equipment)
        return f"{equipment_type} was successfully added."

    def add_team(self, team_type: str, team_name: str, country: str, advantage: int) -> str:
        team_class = {"OutdoorTeam": OutdoorTeam, "IndoorTeam": IndoorTeam}.get(team_type)

        if team_class is None:
            raise Exception("Invalid team type!")

        if self.capacity == 0:
            return "Not enough tournament capacity."

        new_team = team_class(team_name, country, advantage)
        self.capacity -= 1
        self.teams.append(new_team)
        return f"{team_type} was successfully added."

    def sell_equipment(self, equipment_type: str, team_name: str) -> str:
        found_team = self.find_object_by_name(team_name, self.teams)
        found_equipment = next((e for e in reversed(self.equipment) if e.__class__.__name__ == equipment_type), None)

        if found_team.budget < found_equipment.price:
            raise Exception("Budget is not enough!")

        self.equipment.remove(found_equipment)
        found_team.budget -= found_equipment.price
        found_team.equipment.append(found_equipment)

        return f"Successfully sold {equipment_type} to {team_name}."

    def remove_team(self, team_name: str) -> str:
        found_team = self.find_object_by_name(team_name, self.teams)

        if found_team is None:
            raise Exception("No such team!")

        if found_team.wins > 0:
            raise Exception(f"The team has {found_team.wins} wins! Removal is impossible!")

        self.teams.remove(found_team)
        self.capacity += 1
        return f"Successfully removed {team_name}."

    def increase_equipment_price(self, equipment_type: str) -> str:
        selected_equipment = [e for e in self.equipment if e.__class__.__name__ == equipment_type]

        for equipment in selected_equipment:
            equipment.increase_price()

        return f"Successfully changed {len(selected_equipment)}pcs of equipment."

    def play(self, team_name1: str, team_name2: str) -> str:
        team_one = self.find_object_by_name(team_name1, self.teams)
        team_two = self.find_object_by_name(team_name2, self.teams)

        if team_one.__class__.__name__ != team_two.__class__.__name__:
            raise Exception("Game cannot start! Team types mismatch!")

        team_one_total_points = team_one.advantage
        for equipment in team_one.equipment:
            team_one_total_points += equipment.protection

        team_two_total_points = team_two.advantage
        for equipment in team_two.equipment:
            team_two_total_points += equipment.protection

        if team_one_total_points == team_two_total_points:
            return "No winner in this game."

        winner = team_one if team_one_total_points > team_two_total_points else team_two
        winner.win()
        return f"The winner is {winner.name}."

    def get_statistics(self):
        sorted_teams = sorted(self.teams, key=lambda t: -t.wins)

        output = [
            f"Tournament: {self.name}",
            f"Number of Teams: {len(self.teams)}",
            "Teams:"
        ]

        for team in sorted_teams:
            output.append(team.get_statistics())

        return '\n'.join(output)

    @staticmethod
    def find_object_by_name(object_name, collection):
        return next((o for o in collection if o.name == object_name), None)
