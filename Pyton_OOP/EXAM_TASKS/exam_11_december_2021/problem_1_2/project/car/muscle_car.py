from project.car.car import Car


class MuscleCar(Car):
    CAR_TYPE = "MuscleCar"
    MIN_SPEED: int = 250
    MAX_SPEED: int = 450

    @property
    def speed_range(self):
        return range(self.MIN_SPEED, self.MAX_SPEED + 1)
