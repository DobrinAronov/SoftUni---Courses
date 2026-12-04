from project.zones.base_zone import BaseZone


class PirateZone(BaseZone):
    VOLUME = 8

    def __init__(self, code: str):
        super().__init__(code, volume = self.VOLUME)

    def zone_info(self):
        battleships, pirateships = self.find_battleships_and_pirate_ships()

        output = [
            "@Pirate Zone Statistics@",
            f"Code: {self.code}; Volume: {self.volume}",
            f"Battleships currently in the Pirate Zone: {len(self.ships)}, {len(battleships)} out of them are Royal Battleships."
        ]

        if self.ships:
            battleships_names = (ship.name for ship in self.get_ships())
            output.append(f"#{', '.join(battleships_names)}#")

        return '\n'.join(output)
