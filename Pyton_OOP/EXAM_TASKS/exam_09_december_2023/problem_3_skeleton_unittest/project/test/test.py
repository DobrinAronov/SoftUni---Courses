from collections import deque
from unittest import TestCase, main

from project.railway_station import RailwayStation


class TestRailwayStation(TestCase):

    def setUp(self) -> None:
        self.station = RailwayStation("test_name")

    def test_init_type(self):
        self.assertIsInstance(self.station.name, str)
        self.assertIsInstance(self.station.arrival_trains, deque)
        self.assertIsInstance(self.station.departure_trains, deque)

    def test_init(self):
        self.assertEqual("test_name", self.station.name)
        self.assertEqual(deque(), self.station.arrival_trains)
        self.assertEqual(deque(), self.station.departure_trains)

    def test_setter_len_name_less_tree_symbols(self):
        with self.assertRaises(ValueError) as ex:
            self.station.name = "ab"
        self.assertEqual("Name should be more than 3 symbols!", str(ex.exception))

    def test_setter_len_name_equal_tree_symbols(self):
        with self.assertRaises(ValueError) as ex:
            self.station.name = "abc"
        self.assertEqual("Name should be more than 3 symbols!", str(ex.exception))

    def test_setter_success(self):
        self.assertEqual("test_name", self.station._RailwayStation__name)

    def test_new_arrival_on_board(self):
        self.station.new_arrival_on_board("train_1")
        self.station.new_arrival_on_board("train_2")
        self.assertEqual(deque(["train_1", "train_2"]), self.station.arrival_trains)

    def test_train_has_arrived_train_can_not_arrived(self):
        self.station.new_arrival_on_board("train_1")
        result = self.station.train_has_arrived("train_2")

        self.assertEqual("There are other trains to arrive before train_2.", result)
        self.assertEqual(deque(['train_1']), self.station.arrival_trains)

    def test_train_has_arrived_success(self):
        self.station.new_arrival_on_board("train_1")
        result = self.station.train_has_arrived("train_1")

        self.assertEqual("train_1 is on the platform and will leave in 5 minutes.", result)
        self.assertEqual(deque(), self.station.arrival_trains)

    def test_train_has_left_successful(self):
        self.station.departure_trains.append("train_1")
        self.station.departure_trains.append("train_2")
        result = self.station.train_has_left("train_1")

        self.assertTrue(result)
        self.assertTrue(deque(["train_2"]), self.station.departure_trains)

    def test_train_has_left_unsuccessful(self):
        self.station.departure_trains.append("train_1")
        self.station.departure_trains.append("train_2")
        result = self.station.train_has_left("train_2")

        self.assertFalse(result)
        self.assertTrue(deque(["train_1", "train_2"]), self.station.departure_trains)


if __name__ == "__main__":
    main()
