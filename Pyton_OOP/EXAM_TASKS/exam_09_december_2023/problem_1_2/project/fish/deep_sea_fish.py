from project.fish.base_fish import BaseFish


class DeepSeaFish(BaseFish):
    TIME_TO_CATCH = 180
    FISH_TYPE = "DeepSeaFish"

    def __init__(self, name: str, points: float):
        super().__init__(name, points, self.TIME_TO_CATCH)

    @property
    def fish_type(self):
        return self.FISH_TYPE