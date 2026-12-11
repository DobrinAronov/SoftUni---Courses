from project.car.car import Car


class SportsCar(Car):
    CAR_TYPE = "SportsCar"
    MIN_SPEED: int = 400
    MAX_SPEED: int = 600

    @property
    def speed_range(self):
        return range(self.MIN_SPEED, self.MAX_SPEED + 1)