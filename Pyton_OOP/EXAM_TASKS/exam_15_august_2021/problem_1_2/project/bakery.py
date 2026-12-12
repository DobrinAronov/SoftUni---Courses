from project.baked_food.baked_food import BakedFood
from project.baked_food.bread import Bread
from project.baked_food.cake import Cake
from project.drink.drink import Drink
from project.drink.tea import Tea
from project.drink.water import Water
from project.table.inside_table import InsideTable
from project.table.outside_table import OutsideTable
from project.table.table import Table


class Bakery:
    def __init__(self, name: str):
        self.name = name
        self.food_menu: list[BakedFood] = []
        self.drinks_menu: list[Drink] = []
        self.tables_repository: list[Table] = []
        self.total_income: float = 0

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty string or white space!")
        self.__name = value

    def add_food(self, food_type: str, name: str, price: float) -> str | None:
        food_class = {"Bread": Bread, "Cake": Cake}.get(food_type)
        if food_class is None:
            return None

        food = self.find_object_by_name(name, self.food_menu)
        if food:
            raise Exception(f"{food_type} {name} is already in the menu!")

        new_food = food_class(name, price)
        self.food_menu.append(new_food)
        return f"Added {name} ({food_type}) to the food menu"

    def add_drink(self, drink_type: str, name: str, portion: float, brand: str) -> str | None:
        drink_class = {"Tea": Tea, "Water": Water}.get(drink_type)
        if drink_class is None:
            return None

        drink = self.find_object_by_name(name, self.drinks_menu)
        if drink:
            raise Exception(f"{drink_type} {name} is already in the menu!")

        new_drink = drink_class(name, portion, brand)
        self.drinks_menu.append(new_drink)
        return f"Added {new_drink.name} ({new_drink.brand}) to the drink menu"

    def add_table(self, table_type: str, table_number: int, capacity: int) -> str | None:
        table_class = {"InsideTable": InsideTable, "OutsideTable": OutsideTable}.get(table_type)
        if table_class is None:
            return None

        table = self.find_table_by_number(table_number, self.tables_repository)
        if table:
            raise Exception(f"Table {table_number} is already in the bakery!")

        new_table = table_class(table_number, capacity)
        self.tables_repository.append(new_table)
        return f"Added table number {table_number} in the bakery"

    def reserve_table(self, number_of_people: int) -> str:
        available_table = next(
            (t for t in self.tables_repository if not t.is_reserved and t.capacity >= number_of_people), None)
        if available_table is None:
            return f"No available table for {number_of_people} people"

        available_table.reserve(number_of_people)
        return f"Table {available_table.table_number} has been reserved for {number_of_people} people"

    def order_food(self, table_number: int, *food_names: str) -> str:
        table = self.find_table_by_number(table_number, self.tables_repository)
        if table is None:
            return f"Could not find table {table_number}"

        foods_not_in_menu = []

        for food_name in food_names:
            found_food = self.find_object_by_name(food_name, self.food_menu)
            if found_food is None:
                foods_not_in_menu.append(food_name)
            else:
                table.order_food(found_food)

        output = [f"Table {table_number} ordered:"]
        for food in table.food_orders:
            output.append(repr(food))

        if foods_not_in_menu:
            output.append(f"{self.name} does not have in the menu:")
            for food_name in foods_not_in_menu:
                output.append(food_name)

        return '\n'.join(output)

    def order_drink(self, table_number: int, *drink_names):
        table = self.find_table_by_number(table_number, self.tables_repository)
        if table is None:
            return f"Could not find table {table_number}"

        drinks_not_in_menu = []

        for drink_name in drink_names:
            found_drink = self.find_object_by_name(drink_name, self.drinks_menu)
            if found_drink is None:
                drinks_not_in_menu.append(drink_name)
            else:
                table.order_drink(found_drink)

        output = [f"Table {table_number} ordered:"]
        for drink in table.drink_orders:
            output.append(repr(drink))

        if drinks_not_in_menu:
            output.append(f"{self.name} does not have in the menu:")
            for drink_name in drinks_not_in_menu:
                output.append(drink_name)

        return '\n'.join(output)

    def leave_table(self, table_number: int) -> str | None:
        table = self.find_table_by_number(table_number, self.tables_repository)
        if table is None:
            return None

        table_bill = table.get_bill()
        table.clear()

        self.total_income += table_bill
        return f"Table: {table_number}\nBill: {table_bill:.2f}"

    def get_free_tables_info(self) -> str | None:
        free_tables = [t for t in self.tables_repository if not t.is_reserved]

        if not free_tables:
            return None

        output = []
        for table in free_tables:
            output.append(table.free_table_info())

        return '\n'.join(output)

    def get_total_income(self) -> str:
        return f"Total income: {self.total_income:.2f}lv"

    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)

    @staticmethod
    def find_table_by_number(given_number, collection) -> Table | None:
        return next((o for o in collection if o.table_number == given_number), None)
