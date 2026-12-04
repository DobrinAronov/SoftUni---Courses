from project.battleships.base_battleship import BaseBattleship
from project.battleships.pirate_battleship import PirateBattleship
from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone
from project.zones.pirate_zone import PirateZone
from project.zones.royal_zone import RoyalZone


class BattleManager:
    VALID_ZONES = {"RoyalZone": RoyalZone, "PirateZone": PirateZone}
    VALID_SHIPS = {"RoyalBattleship": RoyalBattleship, "PirateBattleship": PirateBattleship}

    def __init__(self):
        self.zones: list[BaseZone] = []
        self.ships: list[BaseBattleship] = []

    def add_zone(self, zone_type: str, zone_code: str) -> str:
        if zone_type not in self.VALID_ZONES.keys():
            raise Exception("Invalid zone type!")

        found_zone = [z for z in self.zones if z.code == zone_code]
        if found_zone:
            raise Exception("Zone already exists!")

        zone = self.VALID_ZONES[zone_type](zone_code)
        self.zones.append(zone)
        return f"A zone of type {zone_type} was successfully added."

    def add_battleship(self, ship_type: str, name: str, health: int, hit_strength: int) -> str:
        if ship_type not in self.VALID_SHIPS:
            raise Exception(f"{ship_type} is an invalid type of ship!")

        ship = self.VALID_SHIPS[ship_type](name, health, hit_strength)
        self.ships.append(ship)
        return f"A new {ship_type} was successfully added."

    @staticmethod
    def add_ship_to_zone(zone: BaseZone, ship: BaseBattleship) -> str:
        if zone.volume == 0:
            return f"Zone {zone.code} does not allow more participants!"

        if ship.health <= 0:
            return f"Ship {ship.name} is considered sunk! Participation not allowed!"

        if not ship.is_available:
            return f"Ship {ship.name} is not available and could not participate!"

        if ship.__class__.__name__[0] != zone.__class__.__name__[0]:
            ship.is_attacking = False
        else:
            ship.is_attacking = True

        ship.is_available = False
        zone.ships.append(ship)
        zone.volume -= 1
        return f"Ship {ship.name} successfully participated in zone {zone.code}."

    def remove_battleship(self, ship_name: str) -> str:
        found_ship = next((s for s in self.ships if s.name == ship_name ), None)
        if found_ship is None:
            return "No ship with this name!"

        if not found_ship.is_available:
            return "The ship participates in zone battles! Removal is impossible!"

        self.ships.remove(found_ship)
        return f"Successfully removed ship {ship_name}."

    def start_battle(self, zone: BaseZone) -> str:

        attackers = [s for s in zone.ships if s.__class__.__name__[0] == zone.__class__.__name__[0]]
        opponents = [s for s in zone.ships if s.__class__.__name__[0] != zone.__class__.__name__[0]]

        if len(zone.ships) < 2 or not attackers or not opponents:
            return "Not enough participants. The battle is canceled."

        attacker_ship = sorted(attackers, key=lambda s: -s.hit_strength)[0]
        opponent_ship = sorted(opponents, key=lambda s: s.health)[0]

        attacker_ship.attack()
        opponent_ship.take_damage(attacker_ship)

        if opponent_ship.health <= 0:
            zone.ships.remove(opponent_ship)
            zone.volume += 1
            self.ships.remove(opponent_ship)
            return f"{opponent_ship.name} lost the battle and was sunk."

        if attacker_ship.ammunition == 0:
            zone.ships.remove(attacker_ship)
            zone.volume += 1
            self.ships.remove(attacker_ship)
            return f"{attacker_ship.name} ran out of ammunition and leaves."

        return "Both ships survived the battle."

    def get_statistics(self):
        available_ships = [s for s in self.ships if s.is_available]
        output = [f"Available Battleships: {len(available_ships)}"]

        if available_ships:
            output.append(f"Available Battleships: {len(available_ships)}")
            output.append(f"#{', '.join((s.name for s in available_ships))}#")
        output.append("***Zones Statistics:***")
        output.append(f"Total Zones: {len(self.zones)}")
        sort_zones = sorted(self.zones, key=lambda z: z.code)
        for curr_zone in sort_zones:
            output.append(curr_zone.zone_info())

        return '\n'.join(output)
