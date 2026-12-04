from project.climbers.arctic_climber import ArcticClimber
from project.climbers.base_climber import BaseClimber
from project.climbers.summit_climber import SummitClimber
from project.peaks.arctic_peak import ArcticPeak
from project.peaks.base_peak import BasePeak
from project.peaks.summit_peak import SummitPeak


class SummitQuestManagerApp:
    def __init__(self):
        self.climbers: list[BaseClimber] = []
        self.peaks: list[BasePeak] = []

    def register_climber(self, climber_type: str, climber_name: str) -> str:
        climber_class = {"ArcticClimber": ArcticClimber, "SummitClimber": SummitClimber}.get(climber_type)

        if climber_class is None:
            return f"{climber_type} doesn't exist in our register."

        found_climber = self.find_object_by_name(climber_name, self.climbers)
        if found_climber:
            return f"{climber_name} has been already registered."

        climber = climber_class(climber_name)
        self.climbers.append(climber)
        return f"{climber_name} is successfully registered as a {climber_type}."

    def peak_wish_list(self, peak_type: str, peak_name: str, peak_elevation: int) -> str:
        peak_class = {"ArcticPeak": ArcticPeak, "SummitPeak": SummitPeak}.get(peak_type)

        if peak_class is None:
            return f"{peak_type} is an unknown type of peak."

        peak = peak_class(peak_name, peak_elevation)
        self.peaks.append(peak)
        return f"{peak_name} is successfully added to the wish list as a {peak_type}."

    def check_gear(self, climber_name: str, peak_name: str, gear: list[str]) -> str | None:
        found_climber = self.find_object_by_name(climber_name, self.climbers)
        found_peak = self.find_object_by_name(peak_name, self.peaks)

        recommended_gear = set(found_peak.get_recommended_gear())
        missing_gear = recommended_gear - set(gear)

        if not missing_gear:
            found_climber.is_prepared = True
            return f"{climber_name} is prepared to climb {peak_name}."

        missing_gear = sorted(missing_gear)
        found_climber.is_prepared = False
        return f"{climber_name} is not prepared to climb {peak_name}. Missing gear: {', '.join(missing_gear)}."

    def perform_climbing(self, climber_name: str, peak_name: str):
        found_climber = self.find_object_by_name(climber_name, self.climbers)
        found_peak = self.find_object_by_name(peak_name, self.peaks)

        if found_climber is None:
            return f"Climber {climber_name} is not registered yet."

        if found_peak is None:
            return f"Peak {peak_name} is not part of the wish list."

        if found_climber.can_climb() and found_climber.is_prepared:
            found_climber.climb(found_peak)

            return f"{climber_name} conquered {peak_name} whose difficulty level is {found_peak.difficulty_level}."

        if not found_climber.is_prepared:
            return f"{climber_name} will need to be better prepared next time."

        found_climber.rest()
        return f"{climber_name} needs more strength to climb {peak_name} and is therefore taking some rest."

    def get_statistics(self):
        sorted_climbers = sorted([c for c in self.climbers if c.conquered_peaks],
                                 key=lambda c: (-len(c.conquered_peaks), c.name))

        climbed_peaks = set()
        for climber in sorted_climbers:
            for peak in climber.conquered_peaks:
                climbed_peaks.add(peak)

        output = [
            f"Total climbed peaks: {len(climbed_peaks)}",
            "**Climber's statistics:**"
        ]

        for climber in sorted_climbers:
            output.append(str(climber))

        return '\n'.join(output)

    @staticmethod
    def find_object_by_name(object_name, collection):
        return next((o for o in collection if o.name == object_name), None)
