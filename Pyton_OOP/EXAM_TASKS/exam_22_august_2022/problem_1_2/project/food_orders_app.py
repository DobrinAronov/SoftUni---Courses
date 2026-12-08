import copy

from project.client import Client
from project.meals.meal import Meal


class FoodOrdersApp:
    AVAILABLE_MEALS = ["Starter", "MainDish", "Dessert"]

    def __init__(self):
        self.menu: list[Meal] = []
        self.clients_list: list[Client] = []
        self.added_meals = 0
        self.receipt_id = 0

    def register_client(self, client_phone_number: str) -> str:
        client = self.find_object_by_phone_number(client_phone_number, self.clients_list)

        if client:
            raise Exception("The client has already been registered!")

        new_client = Client(client_phone_number)
        self.clients_list.append(new_client)
        return f"Client {client_phone_number} registered successfully."

    def add_meals_to_menu(self, *meals: Meal) -> None:
        for meal in meals:
            if isinstance(meal, Meal) and meal.MEAL_TYPE in self.AVAILABLE_MEALS:
                self.menu.append(meal)
                self.added_meals += 1

    def show_menu(self) -> str:
        if len(self.menu) < 5:
            raise Exception("The menu is not ready!")

        menu_list = []
        for meal in self.menu:
            menu_list.append(meal.details())

        return '\n'.join(menu_list)

    def add_meals_to_shopping_cart(self, client_phone_number: str, **meal_names_and_quantities) -> str:
        if len(self.menu) < 5:
            raise Exception("The menu is not ready!")

        client = self.find_object_by_phone_number(client_phone_number, self.clients_list)
        if client is None:
            client = Client(client_phone_number)
            self.clients_list.append(client)

        for meal_name, quantity in meal_names_and_quantities.items():
            found_meal = self.find_object_by_name(meal_name, self.menu)
            if found_meal is None:
                raise Exception(f"{meal_name} is not on the menu!")

            else:
                if found_meal.quantity < quantity:
                    raise Exception(f"Not enough quantity of {found_meal.MEAL_TYPE}: {found_meal.name}!")

        for meal_name, quantity in meal_names_and_quantities.items():
            found_meal = self.find_object_by_name(meal_name, self.menu)
            found_meal.quantity -= quantity

            purchase_meal = copy.copy(found_meal)
            purchase_meal.quantity = quantity
            client.shopping_cart.append(purchase_meal)
            client.bill += purchase_meal.price * quantity

        return f"Client {client_phone_number} successfully ordered {', '.join(m.name for m in client.shopping_cart)} for {client.bill:.2f}lv."

    def cancel_order(self, client_phone_number: str) -> str:
        client = self.find_object_by_phone_number(client_phone_number, self.clients_list)

        if not client.shopping_cart:
            raise Exception("There are no ordered meals!")

        for meal in client.shopping_cart:
            found_meal = self.find_object_by_name(meal.name, self.menu)
            found_meal.quantity += meal.quantity

        client.shopping_cart.clear()
        client.bill = 0

        return f"Client {client_phone_number} successfully canceled his order."

    def finish_order(self, client_phone_number: str) -> str:
        client = self.find_object_by_phone_number(client_phone_number, self.clients_list)

        if not client.shopping_cart:
            raise Exception("There are no ordered meals!")

        total_paid_money = client.bill
        self.receipt_id += 1
        client.shopping_cart.clear()
        client.bill = 0
        return f"Receipt #{self.receipt_id} with total amount of {total_paid_money:.2f} was successfully paid for {client_phone_number}."

    def __str__(self) -> str:
        return f"Food Orders App has {self.added_meals} meals on the menu and {len(self.clients_list)} clients."

    # Help Method
    @staticmethod
    def find_object_by_phone_number(given_number, collection):
        return next((o for o in collection if o.phone_number == given_number), None)

    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)
