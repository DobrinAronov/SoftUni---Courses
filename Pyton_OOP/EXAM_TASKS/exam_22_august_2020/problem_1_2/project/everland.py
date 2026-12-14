from project.rooms.room import Room


class Everland:
    def __init__(self):
        self.rooms: list[Room] = []

    def add_room(self, room: Room) -> None:
        self.rooms.append(room)

    def get_monthly_consumptions(self) -> str:
        total_consumption = sum(r.room_cost for r in self.rooms)
        total_consumption += sum(r.expenses for r in self.rooms)

        return f"Monthly consumption: {total_consumption:.2f}$."

    def pay(self) -> str:
        output = []
        left_rooms = []

        for current_room in self.rooms:
            total_expenses = current_room.expenses + current_room.room_cost

            if current_room.budget >= total_expenses:
                current_room.budget -= total_expenses
                left_rooms.append(current_room)

                output.append(f"{current_room.family_name} paid {total_expenses:.2f}$ and have"
                              f" {current_room.budget:.2f}$ left." )
            else:
                output.append(f"{current_room.family_name} does not have enough budget and must leave the hotel.")

        self.rooms = left_rooms
        return '\n'.join(output)

    def status(self):
        total_population = sum(r.members_count for r in self.rooms)

        output = [f"Total population: {total_population}"]
        for room in self.rooms:
            output.append(f"{room.family_name} with {room.members_count} members."
                          f" Budget: {room.budget:.2f}$, Expenses: {room.expenses:.2f}$")

            if room.children:
                for idx, child in enumerate(room.children, 1):
                    output.append(f"--- Child {idx} monthly cost: {(child.cost * 30):.2f}$")

            if room.appliances:
                monthly_appliances_expenses = sum(a.get_monthly_expense() for a in room.appliances)
                output.append(f"--- Appliances monthly cost: {monthly_appliances_expenses:.2f}$")

        return '\n'.join(output)
