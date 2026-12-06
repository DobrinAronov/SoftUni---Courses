from project.route import Route
from project.user import User
from project.vehicles.base_vehicle import BaseVehicle
from project.vehicles.cargo_van import CargoVan
from project.vehicles.passenger_car import PassengerCar


class ManagingApp:
    def __init__(self):
        self.users: list[User] = []
        self.vehicles: list[BaseVehicle] = []
        self.routes: list[Route] = []

    def register_user(self, first_name: str, last_name: str, driving_license_number: str) -> str:
        user = self.find_user_by_number(driving_license_number, self.users)

        if user:
            return f"{driving_license_number} has already been registered to our platform."

        new_user = User(first_name, last_name, driving_license_number)
        self.users.append(new_user)
        return f"{first_name} {last_name} was successfully registered under DLN-{driving_license_number}"

    def upload_vehicle(self, vehicle_type: str, brand: str, model: str, license_plate_number: str):
        vehicle_class = {"PassengerCar": PassengerCar, "CargoVan": CargoVan}.get(vehicle_type)

        if vehicle_class is None:
            return f"Vehicle type {vehicle_type} is inaccessible."

        vehicle = self.find_vehicle_by_number(license_plate_number, self.vehicles)
        if vehicle:
            return f"{license_plate_number} belongs to another vehicle."

        new_vehicle = vehicle_class(brand, model, license_plate_number)
        self.vehicles.append(new_vehicle)
        return f"{brand} {model} was successfully uploaded with LPN-{license_plate_number}."

    def allow_route(self, start_point: str, end_point: str, length: float):
        for route in self.routes:
            if route.start_point == start_point and route.end_point == end_point and route.length == length:
                return f"{start_point}/{end_point} - {length} km had already been added to our platform."
            elif route.start_point == start_point and route.end_point == end_point and route.length < length:
                return f"{start_point}/{end_point} shorter route had already been added to our platform."
            elif route.start_point == start_point and route.end_point == end_point and route.length > length:
                route.is_locked = True

        route_id = len(self.routes) + 1
        new_route = Route(start_point, end_point, length, route_id)
        self.routes.append(new_route)
        return f"{start_point}/{end_point} - {length} km is unlocked and available to use."

    def make_trip(self, driving_license_number: str, license_plate_number: str,
                  route_id: int, is_accident_happened: bool) -> str:

        user = self.find_user_by_number(driving_license_number, self.users)
        vehicle = self.find_vehicle_by_number(license_plate_number, self.vehicles)
        route = self.find_route_by_number(route_id, self.routes)

        if user.is_blocked:
            return (f"User {driving_license_number} is blocked in the platform!"
                    f" This trip is not allowed.")

        if vehicle.is_damaged:
            return f"Vehicle {license_plate_number} is damaged! This trip is not allowed."

        if route.is_locked:
            return f"Route {route_id} is locked! This trip is not allowed."

        vehicle.drive(route.length)

        if is_accident_happened:
            vehicle.is_damaged = True
            user.decrease_rating()
        else:
            user.increase_rating()

        return (f"{vehicle.brand} {vehicle.model} License plate:"
                f" {vehicle.license_plate_number} Battery:"
                f" {vehicle.battery_level}% Status:"
                f" {'OK' if not vehicle.is_damaged else 'Damaged'}")

    def repair_vehicles(self, count: int) -> str:
        damage_vehicles = [c for c in self.vehicles if c.is_damaged]
        sorted_vehicles = sorted(damage_vehicles, key=lambda v: (v.brand, v.model))

        count_repair_vehicles = min(len(damage_vehicles), count)
        vehicle_for_repair = sorted_vehicles[:count_repair_vehicles]

        for vehicle in vehicle_for_repair:
            vehicle.is_damaged = False
            vehicle.recharge()

        return f"{count_repair_vehicles} vehicles were successfully repaired!"

    def users_report(self):
        output = ["*** E-Drive-Rent ***"]

        for user in sorted(self.users, key=lambda u: -u.rating):
            output.append(str(user))

        return '\n'.join(output)

    # Help methods
    @staticmethod
    def find_user_by_number(given_number, collections):
        return next((u for u in collections if u.driving_license_number == given_number), None)

    @staticmethod
    def find_vehicle_by_number(given_number, collections):
        return next((v for v in collections if v.license_plate_number == given_number), None)

    @staticmethod
    def find_route_by_number(given_number, collections):
        return next((r for r in collections if r.route_id == given_number), None)
