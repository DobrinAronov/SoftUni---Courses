from unittest import TestCase, main

from project.train.train import Train


class TestTrain(TestCase):
    def setUp(self) -> None:
        self.train = Train("Train_name", 5)

    def test_init_type(self):
        self.assertIsInstance(self.train.name, str)
        self.assertIsInstance(self.train.capacity, int)
        self.assertIsInstance(self.train.passengers, list)

    def test_init(self):
        self.assertEqual("Train_name", self.train.name)
        self.assertEqual(5, self.train.capacity)
        self.assertEqual([], self.train.passengers)

    def test_add_not_enough_capacity(self):
        self.train.passengers = ["passenger_1", "passenger_2", "passenger_3",
                                 "passenger_4", "passenger_5"]
        with self.assertRaises(ValueError) as ex:
            self.train.add("passenger_6")

        expected = "Train is full"
        self.assertEqual(expected, str(ex.exception))
        expected_passengers = ["passenger_1", "passenger_2", "passenger_3",
                               "passenger_4", "passenger_5"]

        self.assertEqual(expected_passengers, self.train.passengers)

    def test_add_passenger_already_exist(self):
        self.train.passengers = ["passenger_1", "passenger_2", "passenger_3"]
        with self.assertRaises(ValueError) as ex:
            self.train.add("passenger_2")
        expected = "Passenger passenger_2 Exists"
        self.assertEqual(expected, str(ex.exception))

        expected_passengers = ["passenger_1", "passenger_2", "passenger_3"]
        self.assertEqual(expected_passengers, self.train.passengers)

    def test_add_successful(self):
        self.train.passengers = ["passenger_1", "passenger_2"]
        result = self.train.add("passenger_3")

        self.assertEqual("Added passenger passenger_3", result)
        expected_passengers = ["passenger_1", "passenger_2", "passenger_3"]
        self.assertEqual(expected_passengers, self.train.passengers)

    def test_remove_passenger_does_not_exist(self):
        self.train.passengers = ["passenger_1", "passenger_2", "passenger_3"]
        with self.assertRaises(ValueError) as ex:
            self.train.remove("passenger_4")
        expected = "Passenger Not Found"
        self.assertEqual(expected, str(ex.exception))

        expected_passengers = ["passenger_1", "passenger_2", "passenger_3"]
        self.assertEqual(expected_passengers, self.train.passengers)

    def test_remove_successful(self):
        self.train.passengers = ["passenger_1", "passenger_2", "passenger_3"]
        result = self.train.remove("passenger_2")

        expected = "Removed passenger_2"
        self.assertEqual(expected, result)

        expected_passengers = ["passenger_1", "passenger_3"]
        self.assertEqual(expected_passengers, self.train.passengers)


if __name__ == "__main__":
    main()
