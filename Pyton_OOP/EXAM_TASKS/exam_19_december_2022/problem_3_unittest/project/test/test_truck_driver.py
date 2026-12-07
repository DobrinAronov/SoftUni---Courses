from project.truck_driver import TruckDriver
from unittest import TestCase, main, result


class TestTruckDriver(TestCase):
    def setUp(self) -> None:
        self.driver = TruckDriver("test_name", 2.54)

    def test_init_type(self):
        self.assertIsInstance(self.driver.name, str)
        self.assertIsInstance(self.driver.money_per_mile, float)

    def test_init(self):
        self.assertEqual("test_name", self.driver.name)
        self.assertEqual(2.54, self.driver.money_per_mile)
        self.assertEqual({}, self.driver.available_cargos)
        self.assertEqual(0, self.driver.earned_money)
        self.assertEqual(0, self.driver.miles)

    def test_earned_negative_money_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.driver.earned_money = -0.99
        self.assertEqual("test_name went bankrupt.", str(ex.exception))
        self.assertEqual(0, self.driver.earned_money)

    def test_bankrupt(self):
        self.driver.money_per_mile = 0.01
        self.driver.add_cargo_offer("Hong Kong", 354612)
        with self.assertRaises(ValueError) as ex:
            self.driver.drive_best_cargo_offer()
        self.assertEqual("test_name went bankrupt.", str(ex.exception))

    def test_earned_zero_money_validation(self):
        self.driver.earned_money = 0
        self.assertEqual(0, self.driver.earned_money)

    def test_earned_positive_money_validation(self):
        self.driver.earned_money = 0.01
        self.assertEqual(0.01, self.driver._TruckDriver__earned_money)

    def test_add_cargo_offer_unsuccessful(self):
        with self.assertRaises(Exception) as ex:
            self.driver.available_cargos = {"Sofia": 154}
            self.driver.add_cargo_offer("Sofia", 278)
        self.assertEqual("Cargo offer is already added.", str(ex.exception))
        self.assertEqual({"Sofia": 154}, self.driver.available_cargos)

    def test_add_cargo_offer_successful(self):
        self.driver.available_cargos = {"Sofia": 154}
        result = self.driver.add_cargo_offer("Plovdiv", 113)
        exception = "Cargo for 113 to Plovdiv was added as an offer."
        self.assertEqual(exception, result)
        self.assertEqual({"Sofia": 154, "Plovdiv": 113}, self.driver.available_cargos)

    def test_drive_best_cargo_offer_unsuccessful(self):
        result = self.driver.drive_best_cargo_offer()
        exception = "There are no offers available."
        self.assertEqual(exception, result)
        self.assertEqual({}, self.driver.available_cargos)

    def test_drive_best_cargo_offer_successful(self):
        self.driver.available_cargos = {"Sofia": 154, "Plovdiv": 113}
        result = self.driver.drive_best_cargo_offer()
        exception = "test_name is driving 154 to Sofia."
        self.assertEqual(exception, result)
        self.assertEqual(391.16, self.driver.earned_money)
        self.assertEqual(154, self.driver.miles)

    def test_check_for_activities_test_sleep_repair(self):
        self.driver.earned_money = 245367
        self.driver.check_for_activities(20000)
        self.assertEqual(221367, self.driver.earned_money)

    def test_check_for_activities_test_eat_pump_gas(self):
        self.driver.earned_money = 245367
        self.driver.check_for_activities(3000)
        self.assertEqual(243992, self.driver.earned_money)

    def test_eat(self):
        self.driver.earned_money = 100
        self.driver.eat(750)
        self.assertEqual(80, self.driver.earned_money)

    def test_sleep(self):
        self.driver.earned_money = 100
        self.driver.sleep(3000)
        self.assertEqual(55, self.driver.earned_money)

    def test_pump_gas(self):
        self.driver.earned_money = 1000
        self.driver.pump_gas(4500)
        self.assertEqual(500, self.driver.earned_money)

    def test_repair_truck(self):
        self.driver.earned_money = 10000
        self.driver.repair_truck(20000)
        self.assertEqual(2500, self.driver.earned_money)

    def test__repr__(self):
        self.driver.miles = 1500
        expected = "test_name has 1500 miles behind his back."
        self.assertEqual(expected, repr(self.driver))


if __name__ == "__main__":
    main()
