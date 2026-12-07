from project.band_members.musician import Musician


class Guitarist(Musician):
    AVAILABLE_SKILLS = ["play metal",
                        "play rock",
                        "play jazz"
                        ]
    MUSICIAN_TYPE = "Guitarist"