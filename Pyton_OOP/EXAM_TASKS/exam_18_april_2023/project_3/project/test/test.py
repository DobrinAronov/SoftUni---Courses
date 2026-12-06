from project.robot import Robot
from unittest import TestCase, main


class TestRobot(TestCase):
    def setUp(self) -> None:
        self.robot = Robot("sD543h", 'Education', 50, 1458.57)

    def test_init_type(self):
        self.assertIsInstance(self.robot.robot_id, str)
        self.assertIsInstance(self.robot.category, str)
        self.assertIsInstance(self.robot.available_capacity, int)
        self.assertIsInstance(self.robot.price, float)

    def test_init(self):
        self.assertEqual("sD543h", self.robot.robot_id)
        self.assertEqual("Education", self.robot.category)
        self.assertEqual(50, self.robot.available_capacity)
        self.assertEqual(1458.57, self.robot.price)

    def test_category_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.robot.category = "Test_Category"
        expected = "Category should be one of '['Military', 'Education', 'Entertainment', 'Humanoids']'"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual("Education", self.robot.category)

    def test_price_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.robot.price = -0.9
        self.assertEqual("Price cannot be negative!", str(ex.exception))
        self.assertEqual(1458.57, self.robot.price)

    def test_upgrade_unsuccessful(self):
        self.robot.hardware_upgrades = ["RAM"]
        result = self.robot.upgrade("RAM", 98.15)
        self.assertEqual("Robot sD543h was not upgraded.", result)
        self.assertEqual(["RAM"], self.robot.hardware_upgrades)

    def test_upgrade_successful(self):
        self.robot.hardware_upgrades = ["RAM"]
        result = self.robot.upgrade("Processor", 457.79)
        expected = 'Robot sD543h was upgraded with Processor.'
        self.assertEqual(expected, result)
        self.assertEqual(["RAM", "Processor"], self.robot.hardware_upgrades)
        self.assertEqual(2145.255, self.robot.price)

    def test_update_unsuccessful_equal_version(self):
        self.robot.software_updates = [5.67]
        result = self.robot.update(5.67, 15)
        self.assertEqual("Robot sD543h was not updated.", result)
        self.assertEqual([5.67], self.robot.software_updates)
        self.assertEqual(50, self.robot.available_capacity)

    def test_update_unsuccessful_less_version(self):
        self.robot.software_updates = [5.67]
        result = self.robot.update(5.66, 15)
        self.assertEqual("Robot sD543h was not updated.", result)
        self.assertEqual([5.67], self.robot.software_updates)
        self.assertEqual(50, self.robot.available_capacity)

    def test_update_unsuccessful_not_enough_capacity(self):
        self.robot.software_updates = [5.67]
        result = self.robot.update(5.68, 51)
        self.assertEqual("Robot sD543h was not updated.", result)
        self.assertEqual([5.67], self.robot.software_updates)
        self.assertEqual(50, self.robot.available_capacity)

    def test_update_successful(self):
        self.robot.software_updates = [5.67]
        result = self.robot.update(5.68, 49)
        expected = 'Robot sD543h was updated to version 5.68.'
        self.assertEqual(expected, result)
        self.assertEqual([5.67, 5.68], self.robot.software_updates)
        self.assertEqual(1, self.robot.available_capacity)

    def create_other_robot(self):
        self.other_robot = Robot("24rHer", 'Military', 150, 1458.58)

    def test__gt__self_more_expensive(self):
        self.create_other_robot()
        self.other_robot.price = 1458.56
        result = self.robot > self.other_robot
        expected = 'Robot with ID sD543h is more expensive than Robot with ID 24rHer.'
        self.assertEqual(expected, result)

    def test__gt__equal_prices(self):
        self.create_other_robot()
        self.other_robot.price = 1458.57
        result = self.robot > self.other_robot
        expected = 'Robot with ID sD543h costs equal to Robot with ID 24rHer.'
        self.assertEqual(expected, result)

    def test__gt__other_more_expensive(self):
        self.create_other_robot()
        result = self.robot > self.other_robot
        expected = 'Robot with ID sD543h is cheaper than Robot with ID 24rHer.'
        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
from project.robot import Robot
