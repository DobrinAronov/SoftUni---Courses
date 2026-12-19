from project.player import Player
from project.supply import supply
from project.supply.supply import Supply


class Controller:
    def __init__(self):
        self.players: list[Player] = []
        self.supplies: list[Supply] = []

    def add_player(self, *players: Player) -> str:
        added_player_names = []
        for player in players:
            if player not in self.players:
                self.players.append(player)
                added_player_names.append(player.name)

        return f"Successfully added: {', '.join(added_player_names)}"

    def add_supply(self, *supplies: Supply) -> None:
        for supply in supplies:
            self.supplies.append(supply)

    def sustain(self, player_name: str, sustenance_type: str) -> str | None:
        valid_sustenance_types = ["Food", "Drink"]
        player = self.find_player_by_name(player_name)

        if sustenance_type not in valid_sustenance_types or player is None:
            return None

        if not player.need_sustenance:
            return f"{player_name} have enough stamina."

        added_stamina = 0
        sustenance_name = None
        if sustenance_type == "Food":
            found_food = next((f for f in reversed(self.supplies) if f.supply_type == "Food"), None)
            if found_food is None:
                raise Exception("There are no food supplies left!")
            added_stamina = found_food.energy
            sustenance_name = found_food.name

            for idx in range(len(self.supplies) -1, -1, -1):
                if self.supplies[idx] == found_food:
                    del self.supplies[idx]
                    break

        elif sustenance_type == "Drink":
            found_drink = next((d for d in reversed(self.supplies) if d.supply_type == "Drink"), None)
            if found_drink is None:
                raise Exception("There are no drink supplies left!")
            added_stamina = found_drink.energy
            sustenance_name = found_drink.name

            for idx in range(len(self.supplies) -1, -1, -1):
                if self.supplies[idx] == found_drink:
                    del self.supplies[idx]
                    break

        player.stamina = min(100, player.stamina + added_stamina)
        return f"{player_name} sustained successfully with {sustenance_name}."

    def duel(self, first_player_name: str, second_player_name: str) -> str:
        first_player = self.find_player_by_name(first_player_name)
        second_player = self.find_player_by_name(second_player_name)

        stamina_result = []
        if first_player.stamina == 0:
            stamina_result.append(f"Player {first_player_name} does not have enough stamina.")
        if second_player.stamina == 0:
            stamina_result.append(f"Player {second_player_name} does not have enough stamina.")

        if stamina_result:
            return '\n'.join(stamina_result)

        first_attacker = first_player if first_player.stamina < second_player.stamina else second_player
        second_attacker = second_player if first_attacker == first_player else first_player

        # The duel
        winner = None
        if (second_attacker.stamina - (first_attacker.stamina * 0.5)) <= 0:
            second_attacker.stamina = 0
            winner = first_attacker
        else:
            second_attacker.stamina -= first_attacker.stamina * 0.5

        if winner is None:
            if (first_attacker.stamina - (second_attacker.stamina * 0.5)) <= 0:
                first_attacker.stamina = 0
                winner = second_attacker

            else:
                first_attacker.stamina -= second_attacker.stamina * 0.5

        if winner is None:
            winner = first_player if first_player.stamina > second_player.stamina else second_player

        return f"Winner: {winner.name}"

    def next_day(self) -> None:
        for player in self.players:
            if (player.stamina - (player.age * 2)) <= 0:
                player.stamina = 0
            else:
                player.stamina -= (player.age * 2)

            self.sustain(player.name, "Food")
            self.sustain(player.name, "Drink")

    def __str__(self) -> str:
        output = []
        if self.players:
            for player in self.players:
                output.append(str(player))

        if self.supplies:
            for supply in self.supplies:
                output.append(supply.details())

        return '\n'.join(output)

    # Help methods
    def find_player_by_name(self, given_name) -> Player | None:
        return next((p for p in self.players if p.name == given_name), None)
