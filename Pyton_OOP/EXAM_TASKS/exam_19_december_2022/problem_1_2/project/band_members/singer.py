from project.band_members.musician import Musician


class Singer(Musician):
    AVAILABLE_SKILLS = ["sing high pitch notes", "sing low pitch notes"]

    MUSICIAN_TYPE = "Singer"