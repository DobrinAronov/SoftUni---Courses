from project.appliances.appliance import Appliance
from project.people.child import Child


class Room:
    def __init__(self, name: str, budget: float, members_count: int):
        self.family_name = name
        self.budget = budget
        self.members_count = members_count
        self.children: list[Child] = []
        self.expenses = 0

    @property
    def expenses(self):
        return self.__expenses

    @expenses.setter
    def expenses(self, value):
        if value < 0:
            raise ValueError("Expenses cannot be negative")
        self.__expenses = value

    def calculate_expenses(self, *args) -> None:
        total_cost = 0
        for sequence in args:
            for item in sequence:
                if isinstance(item, Appliance):
                    total_cost += item.get_monthly_expense()
                else:
                    total_cost += item.cost * 30

        self.expenses = total_cost
