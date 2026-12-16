from project.clients.base_client import BaseClient
from project.clients.regular_client import RegularClient
from project.clients.vip_client import VIPClient
from project.waiters.base_waiter import BaseWaiter
from project.waiters.full_time_waiter import FullTimeWaiter
from project.waiters.half_time_waiter import HalfTimeWaiter


class SphereRestaurantApp:
    def __init__(self):
        self.waiters: list[BaseWaiter] = []
        self.clients: list[BaseClient] = []

    def hire_waiter(self, waiter_type: str, waiter_name: str, hours_worked: int) -> str:
        waiter_class = {"FullTimeWaiter": FullTimeWaiter, "HalfTimeWaiter": HalfTimeWaiter}.get(waiter_type)
        if waiter_class is None:
            return f"{waiter_type} is not a recognized waiter type."

        waiter = self.find_waiter_by_name(waiter_name)
        if waiter:
            return f"{waiter_name} is already on the staff."

        new_waiter = waiter_class(waiter_name, hours_worked)
        self.waiters.append(new_waiter)

        return f"{waiter_name} is successfully hired as a {waiter_type}."

    def admit_client(self, client_type: str, client_name: str) -> str:
        client_class = {"RegularClient": RegularClient, "VIPClient": VIPClient}.get(client_type)
        if client_class is None:
            return f"{client_type} is not a recognized client type."

        client = self.find_client_by_name(client_name)
        if client:
            return f"{client_name} is already a client."

        new_client = client_class(client_name)
        self.clients.append(new_client)

        return f"{client_name} is successfully admitted as a {client_type}."

    def process_shifts(self, waiter_name: str) -> str:
        waiter = self.find_waiter_by_name(waiter_name)
        if waiter is None:
            return f"No waiter found with the name {waiter_name}."

        return waiter.report_shift()

    def process_client_order(self, client_name: str, order_amount: float) -> str:
        client = self.find_client_by_name(client_name)
        if client is None:
            return f"{client_name} is not a registered client."

        points_earned = client.earning_points(order_amount)
        return f"{client_name} earned {points_earned} points from the order."

    def apply_discount_to_client(self, client_name: str):
        client = self.find_client_by_name(client_name)
        if client is None:
            return f"{client_name} cannot get a discount because this client is not admitted!"

        discount_percentage, remaining_points = client.apply_discount()
        return f"{client_name} received a {discount_percentage}% discount. Remaining points {remaining_points}"

    def generate_report(self):
        total_earnings = sum(w.calculate_earnings() for w in self.waiters)
        total_client_points = sum(c.points for c in self.clients)

        output = ["$$ Monthly Report $$",
                  f"Total Earnings: ${total_earnings:.2f}",
                  f"Total Clients Unused Points: {total_client_points}",
                  f"Total Clients Count: {len(self.clients)}",
                  "** Waiter Details **"
                  ]

        waiter_earning = {}
        for waiter in self.waiters:
            if waiter.name not in waiter_earning:
                waiter_earning[waiter.name] = 0
            waiter_earning[waiter.name] += waiter.calculate_earnings()

        for waiter_name, waiter_earn in sorted(waiter_earning.items(), key=lambda w: -w[1]):
            output.append(f"Name: {waiter_name}, Total earnings: ${waiter_earn:.2f}")

        return '\n'.join(output)

    # Help methods
    def find_waiter_by_name(self, given_name) -> BaseWaiter | None:
        return next((w for w in self.waiters if w.name == given_name), None)

    def find_client_by_name(self, given_name) -> BaseClient | None:
        return next((c for c in self.clients if c.name == given_name), None)
