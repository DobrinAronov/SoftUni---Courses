from project.battleships.base_battleship import BaseBattleship


class RoyalBattleship(BaseBattleship):
    AMMUNITION = 100
    REDUCE_AMMUNITION = 25
    SHIP_TYPE = "Royal"

    def __init__(self, name: str, health: int, hit_strength: int):
        super().__init__(name, health, hit_strength, self.AMMUNITION)

    def attack(self):
        self.ammunition -= self.REDUCE_AMMUNITION
        if self.ammunition < 0:
            self.ammunition = 0