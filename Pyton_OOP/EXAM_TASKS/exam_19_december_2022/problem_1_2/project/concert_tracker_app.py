from project.band import Band
from project.band_members.drummer import Drummer
from project.band_members.guitarist import Guitarist
from project.band_members.musician import Musician
from project.band_members.singer import Singer
from project.concert import Concert


class ConcertTrackerApp:
    VALID_MUSICIANS = ["Guitarist", "Drummer", "Singer"]

    def __init__(self):
        self.bands: list[Band] = []
        self.musicians: list[Musician] = []
        self.concerts: list[Concert] = []

    def create_musician(self, musician_type: str, name: str, age: int) -> str:
        musician_class = {"Guitarist": Guitarist, "Drummer": Drummer, "Singer": Singer}.get(musician_type)

        if musician_class is None:
            raise ValueError("Invalid musician type!")

        musician = self.find_object_by_name(name, self.musicians)
        if musician:
            raise Exception(f"{name} is already a musician!")

        new_musician = musician_class(name, age)
        self.musicians.append(new_musician)
        return f"{new_musician.name} is now a {musician_type}."

    def create_band(self, name: str) -> str:
        band = self.find_object_by_name(name, self.bands)
        if band:
            raise Exception(f"{band.name} band is already created!")

        new_band = Band(name)
        self.bands.append(new_band)
        return f"{new_band.name} was created."

    def create_concert(self, genre: str, audience: int, ticket_price: float, expenses: float, place: str) -> str:
        concert = self.find_object_by_place(place, self.concerts)

        if concert:
            raise Exception(f"{concert.place} is already registered for {concert.genre} concert!")

        new_concert = Concert(genre, audience, ticket_price, expenses, place)
        self.concerts.append(new_concert)
        return f"{new_concert.genre} concert in {new_concert.place} was added."

    def add_musician_to_band(self, musician_name: str, band_name: str) -> str:
        band = self.find_object_by_name(band_name, self.bands)
        musician = self.find_object_by_name(musician_name, self.musicians)

        if musician is None:
            raise Exception(f"{musician_name} isn't a musician!")

        if band is None:
            raise Exception(f"{band_name} isn't a band!")

        band.members.append(musician)
        return f"{musician_name} was added to {band_name}."

    def remove_musician_from_band(self, musician_name: str, band_name: str) -> str:
        band = self.find_object_by_name(band_name, self.bands)

        if band is None:
            raise Exception(f"{band_name} isn't a band!")

        musician = self.find_object_by_name(musician_name, band.members)

        if musician is None:
            raise Exception(f"{musician_name} isn't a member of {band_name}!")

        band.members.remove(musician)
        return f"{musician_name} was removed from {band_name}."

    def start_concert(self, concert_place: str, band_name: str) -> str:
        concert = self.find_object_by_place(concert_place, self.concerts)
        band = self.find_object_by_name(band_name, self.bands)

        singer_check = False
        drummer_check = False
        guitarist_check = False

        for member in band.members:
            if member.MUSICIAN_TYPE == "Singer":
                singer_check = True
            elif member.MUSICIAN_TYPE == "Drummer":
                drummer_check = True
            elif member.MUSICIAN_TYPE == "Guitarist":
                guitarist_check = True

            if singer_check and drummer_check and guitarist_check:
                break

        else:
            raise Exception(f"{band.name} can't start the concert because it doesn't have enough members!")

        concert_type = concert.genre
        needed_skills = {}

        if concert_type == "Rock":
            needed_skills = {"Drummer": ["play the drums with drumsticks"],
                             "Singer": ["sing high pitch notes"],
                             "Guitarist": ["play rock"]
                             }

        elif concert_type == "Metal":
            needed_skills = {"Drummer": ["play the drums with drumsticks"],
                             "Singer": ["sing low pitch notes"],
                             "Guitarist": ["play metal"]
                             }

        elif concert_type == "Jazz":
            needed_skills = {"Drummer": ["play the drums with drum brushes"],
                             "Singer": ["sing high pitch notes", "sing low pitch notes"],
                             "Guitarist": ["play jazz"]
                             }

        for member in band.members:
            request_skills = needed_skills[member.MUSICIAN_TYPE]

            if not all(skill in member.skills for skill in request_skills):
                raise Exception(f"The {band_name} band is not ready to play at the concert!")

        profit = (concert.audience * concert.ticket_price) - concert.expenses

        return f"{band_name} gained {profit:.2f}$ from the {concert.genre} concert in {concert_place}."

    # Help method
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)

    @staticmethod
    def find_object_by_place(given_place, collection):
        return next((o for o in collection if o.place == given_place), None)
