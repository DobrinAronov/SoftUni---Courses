from math import floor

from project.clients.base_client import BaseClient


class RegularClient(BaseClient):
    MEMBER_TYPE = "Regular"

    def __init__(self, name: str):
        super().__init__(name, self.MEMBER_TYPE)

    def earning_points(self, order_amount) -> int:
        earned_points = floor(order_amount / 10)
        self.points += earned_points

        return earned_points