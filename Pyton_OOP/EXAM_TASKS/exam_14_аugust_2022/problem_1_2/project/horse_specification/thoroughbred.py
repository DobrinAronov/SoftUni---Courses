from project.horse_specification.horse import Horse


class Thoroughbred(Horse):
    MAX_SPEED = 140
    INCREASE_SPEED = 3
    HORSE_TYPE = "Thoroughbred"

    def train(self):
        self.speed = min(self.MAX_SPEED, self.speed + self.INCREASE_SPEED)