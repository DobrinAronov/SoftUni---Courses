from unittest import TestCase, main

from project.restaurant import Restaurant


class TestRestaurant(TestCase):
    def setUp(self) -> None:
        self.restaurant = Restaurant("Test_name", 3)

    def test_init_type(self):
        self.assertIsInstance(self.restaurant.name, str)
        self.assertIsInstance(self.restaurant.capacity, int)
        self.assertIsInstance(self.restaurant.waiters, list)

    def test_init(self):
        self.assertEqual("Test_name", self.restaurant.name)
        self.assertEqual(3, self.restaurant.capacity)
        self.assertEqual([], self.restaurant.waiters)

    def test_valid_name_empty_string(self):
        with self.assertRaises(ValueError) as ex:
            self.restaurant.name = ""
        self.assertEqual("Invalid name!", str(ex.exception))
        self.assertEqual("Test_name", self.restaurant.name)

    def test_valid_name_test_whitespace(self):
        with self.assertRaises(ValueError) as ex:
            self.restaurant.name = "    "
        self.assertEqual("Invalid name!", str(ex.exception))
        self.assertEqual("Test_name", self.restaurant.name)

    def test_valid_capacity(self):
        with self.assertRaises(ValueError) as ex:
            self.restaurant.capacity = -1
        self.assertEqual("Invalid capacity!", str(ex.exception))
        self.assertEqual(3, self.restaurant.capacity)

    def test_get_waiters_no_min_max_earning(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.get_waiters(None, None)
        expected = [{"name": "waiter_1", "total_earnings": 25.60},
                    {"name": "waiter_2", "total_earnings": 32.30}]

        self.assertEqual(expected, result)

    def test_get_waiters_no_min_max_exist(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.get_waiters(None, 31.99)
        expected = [{"name": "waiter_1", "total_earnings": 25.60}]

        self.assertEqual(expected, result)

    def test_get_waiters__min_exist_no_max(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.get_waiters(25.61, None)
        expected = [{"name": "waiter_2", "total_earnings": 32.30}]

        self.assertEqual(expected, result)

    def test_get_waiters(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.get_waiters(25.61, 32.29)
        expected = []

        self.assertEqual(expected, result)

    def test_add_waiter_no_capacity(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30},
                                   {"name": "waiter_2", "total_earnings": 15.17}]

        result = self.restaurant.add_waiter("waiter_4")
        self.assertEqual("No more places!", result)

        expected_waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                            {"name": "waiter_2", "total_earnings": 32.30},
                            {"name": "waiter_2", "total_earnings": 15.17}]
        self.assertEqual(expected_waiters, self.restaurant.waiters)

    def test_add_waiter_name_exist(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]
        result = self.restaurant.add_waiter("waiter_1")
        self.assertEqual("The waiter waiter_1 already exists!", result)

        expected_waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                            {"name": "waiter_2", "total_earnings": 32.30}]
        self.assertEqual(expected_waiters, self.restaurant.waiters)

    def test_add_waiter_successful(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.add_waiter("waiter_3")
        self.assertEqual("The waiter waiter_3 has been added.", result)

        expected_waiters = [{'name': 'waiter_1', 'total_earnings': 25.6},
                            {'name': 'waiter_2', 'total_earnings': 32.3},
                            {'name': 'waiter_3'}]
        self.assertEqual(expected_waiters, self.restaurant.waiters)

    def test_remove_waiter_waiter_does_not_exist(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.remove_waiter("waiter_3")
        self.assertEqual("No waiter found with the name waiter_3.", result)

        expected_waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                            {"name": "waiter_2", "total_earnings": 32.30}]
        self.assertEqual(expected_waiters, self.restaurant.waiters)

    def test_remove_waiter_waiter_successful(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30}]

        result = self.restaurant.remove_waiter("waiter_2")
        self.assertEqual("The waiter waiter_2 has been removed.", result)

        expected_waiters = [{"name": "waiter_1", "total_earnings": 25.60}, ]
        self.assertEqual(expected_waiters, self.restaurant.waiters)

    def test_get_total_earnings(self):
        self.restaurant.waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                                   {"name": "waiter_2", "total_earnings": 32.30},
                                   {"name": "waiter_2", "total_earnings": 15.17}]

        result = self.restaurant.get_total_earnings()
        self.assertEqual(73.07, result)

        expected_waiters = [{"name": "waiter_1", "total_earnings": 25.60},
                            {"name": "waiter_2", "total_earnings": 32.30},
                            {"name": "waiter_2", "total_earnings": 15.17}]
        self.assertEqual(expected_waiters, self.restaurant.waiters)


if __name__ == "__main__":
    main()
