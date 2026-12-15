from project.zones.base_zone import BaseZone


class PirateZone(BaseZone):
    INITIAL_VOLUME = 8
    ZONE_TYPE = "PirateZone"

    def __init__(self, code: str):
        super().__init__(code, self.INITIAL_VOLUME)

    def zone_info(self):
        royal_ships = [s for s in self.ships if s.SHIP_TYPE == "Royal"]
        output = [
            "@Pirate Zone Statistics@",
            f"Code: {self.code}; Volume: {self.volume}",
            "Battleships currently in the Pirate Zone: "
            f"{len(self.ships)}, {len(royal_ships)} out of them are Royal Battleships.",
        ]

        if self.ships:
            sorted_ship = self.get_ships()
            output.append(f"#{', '.join([s.name for s in sorted_ship])}#")

        return '\n'.join(output)