import copy

from project.booths.booth import Booth
from project.booths.open_booth import OpenBooth
from project.booths.private_booth import PrivateBooth
from project.delicacies.delicacy import Delicacy
from project.delicacies.gingerbread import Gingerbread
from project.delicacies.stolen import Stolen


class ChristmasPastryShopApp:
    def __init__(self):
        self.booths: list[Booth] = []
        self.delicacies: list[Delicacy] = []
        self.income: float = 0.0

    def add_delicacy(self, type_delicacy: str, name: str, price: float) -> str:
        delicacy_class = {"Gingerbread": Gingerbread, "Stolen": Stolen}.get(type_delicacy)

        if delicacy_class is None:
            raise Exception(f"{type_delicacy} is not on our delicacy menu!")

        delicacy = self.find_object_by_name(name, self.delicacies)

        if delicacy:
            raise Exception(f"{name} already exists!")

        new_delicacy = delicacy_class(name, price)
        self.delicacies.append(new_delicacy)
        return f"Added delicacy {new_delicacy.name} - {type_delicacy} to the pastry shop."

    def add_booth(self, type_booth: str, booth_number: int, capacity: int) -> str:
        booth_class = {"Open Booth": OpenBooth, "Private Booth": PrivateBooth}.get(type_booth)
        if booth_class is None:
            raise Exception(f"{type_booth} is not a valid booth!")

        booth = self.find_object_by_booth_number(booth_number, self.booths)
        if booth:
            raise Exception(f"Booth number {booth_number} already exists!")

        new_booth = booth_class(booth_number, capacity)
        self.booths.append(new_booth)
        return f"Added booth number {booth_number} in the pastry shop."

    def reserve_booth(self, number_of_people: int) -> str:
        found_booth = next((b for b in self.booths if not b.is_reserved and b.capacity >= number_of_people), None)

        if found_booth is None:
            raise Exception(f"No available booth for {number_of_people} people!")

        found_booth.reserve(number_of_people)
        return f"Booth {found_booth.booth_number} has been reserved for {number_of_people} people."

    def order_delicacy(self, booth_number: int, delicacy_name: str) -> str:
        found_boot = self.find_object_by_booth_number(booth_number, self.booths)
        if found_boot is None:
            raise Exception(f"Could not find booth {booth_number}!")

        found_delicacy = self.find_object_by_name(delicacy_name, self.delicacies)
        if found_delicacy is None:
            raise Exception(f"No {delicacy_name} in the pastry shop!")

        found_boot.delicacy_orders.append(found_delicacy)
        return f"Booth {booth_number} ordered {delicacy_name}."

    def leave_booth(self, booth_number: int) -> str:
        found_boot = self.find_object_by_booth_number(booth_number, self.booths)

        bill = found_boot.price_for_reservation
        bill += sum(o.price for o in found_boot.delicacy_orders)

        self.income += bill
        found_boot.delicacy_orders.clear()
        found_boot.is_reserved = False
        found_boot.price_for_reservation = 0
        return f"Booth {booth_number}:\nBill: {bill:.2f}lv."

    def get_income(self) ->str:
        return f"Income: {self.income:.2f}lv."

    #Help method
    @staticmethod
    def find_object_by_name(given_name, collection):
        return next((o for o in collection if o.name == given_name), None)

    @staticmethod
    def find_object_by_booth_number(given_number, collection):
        return next((o for o in collection if o.booth_number == given_number), None)

