from project.horse_specification.horse import Horse


class Appaloosa(Horse):
    MAX_SPEED = 120
    INCREASE_SPEED = 2
    HORSE_TYPE = "Appaloosa"

    def train(self):
        self.speed = min(self.MAX_SPEED, self.speed + self.INCREASE_SPEED)