from project.divers.base_diver import BaseDiver
from project.divers.free_diver import FreeDiver
from project.divers.scuba_diver import ScubaDiver
from project.fish.base_fish import BaseFish
from project.fish.deep_sea_fish import DeepSeaFish
from project.fish.predatory_fish import PredatoryFish


class NauticalCatchChallengeApp:
    def __init__(self):
        self.divers: list[BaseDiver] = []
        self.fish_list: list[BaseFish] = []

    def dive_into_competition(self, diver_type: str, diver_name: str) -> str:
        diver_class = {"FreeDiver": FreeDiver, "ScubaDiver": ScubaDiver}.get(diver_type)
        if diver_class is None:
            return f"{diver_type} is not allowed in our competition."

        diver = self.find_object_by_name(diver_name, self.divers)
        if diver:
            return f"{diver_name} is already a participant."

        new_diver = diver_class(diver_name)
        self.divers.append(new_diver)
        return f"{diver_name} is successfully registered for the competition as a {diver_type}."

    def swim_into_competition(self, fish_type: str, fish_name: str, points: float) -> str:
        fish_class = {"PredatoryFish": PredatoryFish, "DeepSeaFish": DeepSeaFish}.get(fish_type)
        if fish_class is None:
            return f"{fish_type} is forbidden for chasing in our competition."

        fish = self.find_object_by_name(fish_name, self.fish_list)
        if fish:
            return f"{fish_name} is already permitted."

        new_fish = fish_class(fish_name, points)
        self.fish_list.append(new_fish)
        return f"{fish_name} is allowed for chasing as a {fish_type}."

    def chase_fish(self, diver_name: str, fish_name: str, is_lucky: bool) -> str | None:
        diver = self.find_object_by_name(diver_name, self.divers)
        if diver is None:
            return f"{diver_name} is not registered for the competition."

        fish = self.find_object_by_name(fish_name, self.fish_list)
        if fish is None:
            return f"The {fish_name} is not allowed to be caught in this competition."

        if diver.has_health_issue:
            return f"{diver_name} will not be allowed to dive, due to health issues."

        if diver.oxygen_level < fish.time_to_catch:
            diver.miss(fish.time_to_catch)
            return f"{diver_name} missed a good {fish_name}."

        if diver.oxygen_level == fish.time_to_catch:
            if is_lucky:
                diver.hit(fish)
                return f"{diver_name} hits a {fish.points}pt. {fish_name}."
            else:
                diver.miss(fish.time_to_catch)
                return f"{diver_name} missed a good {fish_name}."

        if diver.oxygen_level > fish.time_to_catch:
            diver.hit(fish)
            return f"{diver_name} hits a {fish.points}pt. {fish_name}."

    def health_recovery(self) -> str:
        recovered_divers = 0
        for diver in self.divers:
            if diver.has_health_issue:
                diver.update_health_status()
                diver.renew_oxy()
                recovered_divers += 1

        return f"Divers recovered: {recovered_divers}"

    def diver_catch_report(self, diver_name: str) -> str | None:
        diver = self.find_object_by_name(diver_name, self.divers)
        if diver is None:
            return None

        output = [f"**{diver_name} Catch Report**"]

        if diver.catch:
            for fish in diver.catch:
                output.append(fish.fish_details())

        return '\n'.join(output)

    def competition_statistics(self) -> str:
        output = ["**Nautical Catch Challenge Statistics**"]

        healthy_divers = [d for d in self.divers if not d.has_health_issue]

        for diver in sorted(healthy_divers, key=lambda d: (-d.competition_points, -len(d.catch), d.name)):
            output.append(str(diver))

        return '\n'.join(output)

    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)
