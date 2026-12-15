from project.zones.base_zone import BaseZone


class RoyalZone(BaseZone):
    INITIAL_VOLUME = 10
    ZONE_TYPE = "RoyalZone"

    def __init__(self, code: str):
        super().__init__(code, self.INITIAL_VOLUME)

    def zone_info(self):
        pirate_ships = [s for s in self.ships if s.SHIP_TYPE == "Pirate"]
        output = [
            "@Royal Zone Statistics@",
            f"Code: {self.code}; Volume: {self.volume}",
            "Battleships currently in the Royal Zone: "
            f"{len(self.ships)}, {len(pirate_ships)} out of them are Pirate Battleships.",
        ]

        if self.ships:
            sorted_ship = self.get_ships()
            output.append(f"#{', '.join([s.name for s in sorted_ship])}#")

        return '\n'.join(output)
