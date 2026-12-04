from project.zones.base_zone import BaseZone


class RoyalZone(BaseZone):
    VOLUME = 10

    def __init__(self, code: str):
        super().__init__(code, self.VOLUME)

    def zone_info(self):
        _, pirateships = self.find_battleships_and_pirate_ships()

        output = [
            "@Royal Zone Statistics@",
            f"Code: {self.code}; Volume: {self.volume}",
            f"Battleships currently in the Royal Zone: "
            f"{len(self.ships)}, {len(pirateships)} out of them are Pirate Battleships."
        ]

        if self.ships:
            ships_names = [s.name for s in self.get_ships()]
            output.append(f"#{', '.join(ships_names)}#")

        return '\n'.join(output)

