from project.battleships.base_battleship import BaseBattleship
from project.battleships.pirate_battleship import PirateBattleship
from project.battleships.royal_battleship import RoyalBattleship
from project.zones.base_zone import BaseZone
from project.zones.pirate_zone import PirateZone
from project.zones.royal_zone import RoyalZone


class BattleManager:
    def __init__(self):
        self.zones: list[BaseZone] = []
        self.ships: list[BaseBattleship] = []

    def add_zone(self, zone_type: str, zone_code: str) -> str:
        zone_class = {"RoyalZone": RoyalZone, "PirateZone": PirateZone}.get(zone_type)
        if zone_class is None:
            raise Exception("Invalid zone type!")

        zone = self.find_zone_by_code(zone_code)
        if zone:
            raise Exception("Zone already exists!")

        new_zone = zone_class(zone_code)
        self.zones.append(new_zone)
        return f"A zone of type {zone_type} was successfully added."

    def add_battleship(self, ship_type: str, name: str, health: int, hit_strength: int) -> str:
        ship_class = {"RoyalBattleship": RoyalBattleship, "PirateBattleship": PirateBattleship}.get(ship_type)

        if ship_class is None:
            raise Exception(f"{ship_type} is an invalid type of ship!")

        new_ship = ship_class(name, health, hit_strength)
        self.ships.append(new_ship)
        return f"A new {ship_type} was successfully added."

    def add_ship_to_zone(self, zone: BaseZone, ship: BaseBattleship) -> str:
        if zone.volume <= 0:
            return f"Zone {zone.code} does not allow more participants!"

        if ship.health <= 0:
            return f"Ship {ship.name} is considered sunk! Participation not allowed!"

        if not ship.is_available:
            return f"Ship {ship.name} is not available and could not participate!"

        if ship.SHIP_TYPE.lower() not in zone.ZONE_TYPE.lower():
            ship.is_attacking = False
        elif ship.SHIP_TYPE.lower() in zone.ZONE_TYPE.lower():
            ship.is_attacking = True

        ship.is_available = False
        zone.ships.append(ship)
        zone.volume -= 1
        return f"Ship {ship.name} successfully participated in zone {zone.code}."

    def remove_battleship(self, ship_name: str) -> str:
        ship = self.find_ship_by_name(ship_name)

        if ship is None:
            return "No ship with this name!"

        if not ship.is_available:
            return "The ship participates in zone battles! Removal is impossible!"

        self.ships.remove(ship)
        return f"Successfully removed ship {ship_name}."

    def start_battle(self, zone: BaseZone) -> str:
        attack_ships = [s for s in zone.ships if s.is_attacking]

        target_ships = [s for s in zone.ships if not s.is_attacking]

        if not (attack_ships and target_ships):
            return "Not enough participants. The battle is canceled."

        attacker = sorted(attack_ships, key=lambda s: -s.hit_strength)[0]
        taget = sorted(target_ships, key=lambda s: -s.health)[0]

        attacker.attack()
        taget.take_damage(attacker)

        if taget.health <= 0:
            zone.ships.remove(taget)
            self.ships.remove(taget)
            return f"{taget.name} lost the battle and was sunk."

        if attacker.ammunition <= 0:
            zone.ships.remove(attacker)
            self.ships.remove(attacker)
            return f"{attacker.name} ran out of ammunition and leaves."

        return "Both ships survived the battle."

    def get_statistics(self) -> str:
        available_ship_names = [s.name for s in self.ships if s.is_available]

        output = [f"Available Battleships: {len(available_ship_names)}"]
        if available_ship_names:
            output.append(f"#{', '.join(available_ship_names)}#")

        output.append("***Zones Statistics:***")
        output.append(f"Total Zones: {len(self.zones)}")

        if self.zones:
            for zone in sorted(self.zones, key=lambda z: z.code):
                output.append(zone.zone_info())

        return '\n'.join(output)

    # Help methods
    def find_zone_by_code(self, given_code) -> BaseZone | None:
        return next((z for z in self.zones if z.code == given_code), None)

    def find_ship_by_name(self, given_name) -> BaseBattleship | None:
        return next((s for s in self.ships if s.name == given_name), None)
