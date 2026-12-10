from project.plantation import Plantation
from unittest import TestCase, main


class TestPlantation(TestCase):
    def setUp(self) -> None:
        self.plantation = Plantation(5)

    def test_init(self):
        self.assertIsInstance(self.plantation.size, int)
        self.assertEqual(5, self.plantation.size)
        self.assertEqual({}, self.plantation.plants)
        self.assertEqual([], self.plantation.workers)

    def test_size_validation(self):
        with self.assertRaises(ValueError)as ex:
            self.plantation.size = -1
        self.assertEqual("Size must be positive number!", str(ex.exception))
        self.assertEqual(5, self.plantation._Plantation__size)

    def test_hire_worker_unsuccessful(self):
        self.plantation.workers = ["worker_1"]
        with self.assertRaises(ValueError) as ex:
            self.plantation.hire_worker("worker_1")
        self.assertEqual("Worker already hired!", str(ex.exception))
        self.assertEqual(["worker_1"], self.plantation.workers)

    def test_hire_worker_successful(self):
        self.plantation.workers = ["worker_1"]
        result = self.plantation.hire_worker("worker_2")
        self.assertEqual("worker_2 successfully hired.", result)
        expected = ["worker_1", "worker_2"]
        self.assertEqual(expected, self.plantation.workers)

    def test__len___method(self):
        self.plantation.plants = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5"]}
        result = len(self.plantation)
        self.assertEqual(5, result)
        expected = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5"]}
        self.assertEqual(expected, self.plantation.plants)

    def test_planting_worker_does_not_exist(self):
        self.plantation.workers = ["worker_1"]
        with self.assertRaises(ValueError) as ex:
            self.plantation.planting("worker_2", "plant_1")
        expected = "Worker with name worker_2 is not hired!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({}, self.plantation.plants)

    def test_planting_space_is_equal_to_size(self):
        self.plantation.workers = ["worker_1", "worker_2"]
        self.plantation.plants = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5"]}
        with self.assertRaises(ValueError) as ex:
            self.plantation.planting("worker_2", "plant_1")
        expected = "The plantation is full!"
        self.assertEqual(expected, str(ex.exception))
        expected_plants = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5"]}

        self.assertEqual(expected_plants, self.plantation.plants)

    def test_planting_not_enough_space(self):
        self.plantation.workers = ["worker_1", "worker_2"]
        self.plantation.plants = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5", "plant_6"]}
        with self.assertRaises(ValueError) as ex:
            self.plantation.planting("worker_2", "plant_1")
        expected = "The plantation is full!"
        self.assertEqual(expected, str(ex.exception))
        expected_plants = {"worker_1": ["plant_1", "plant_2", "plant_3"],
                                  "worker_2": ["plant_4", "plant_5", "plant_6"]}

        self.assertEqual(expected_plants, self.plantation.plants)

    def test_planting_worker_in_plants(self):
        self.plantation.workers = ["worker_1", "worker_2"]
        self.plantation.plants = {"worker_1": ["plant_1", "plant_2"],
                                  "worker_2": ["plant_4", "plant_5"]}

        result = self.plantation.planting("worker_2", "plant_1")
        expected = "worker_2 planted plant_1."

        self.assertEqual(expected, result)
        expected_plants = {"worker_1": ["plant_1", "plant_2"],
                                  "worker_2": ["plant_4", "plant_5", "plant_1"]}
        self.assertEqual(expected_plants, self.plantation.plants)

    def test_planting_worker_not_in_plants(self):
        self.plantation.workers = ["worker_1", "worker_2", "worker_3"]

        self.plantation.plants = {"worker_1": ["plant_1", "plant_2"],
                                  "worker_2": ["plant_4", "plant_5"]}

        result = self.plantation.planting("worker_3", "plant_3")
        expected = "worker_3 planted it's first plant_3."

        self.assertEqual(expected, result)
        expected_plants = {"worker_1": ["plant_1", "plant_2"],
                            "worker_2": ["plant_4", "plant_5"],
                           "worker_3": ["plant_3"]}
        self.assertEqual(expected_plants, self.plantation.plants)

    def test__str__method(self):
        self.plantation.workers = ["worker_1", "worker_2", "worker_3"]

        self.plantation.plants = {"worker_1": ["plant_1", "plant_2"],
                                  "worker_2": ["plant_4", "plant_5"]}

        result = str(self.plantation)
        expected = ("Plantation size: 5\n"
                    "worker_1, worker_2, worker_3\n"
                    "worker_1 planted: plant_1, plant_2\n"
                    "worker_2 planted: plant_4, plant_5")
        self.assertEqual(expected, result)

    def test__repr__method(self):
        self.plantation.workers = ["worker_1", "worker_2", "worker_3"]

        self.plantation.plants = {"worker_1": ["plant_1", "plant_2"],
                                  "worker_2": ["plant_4", "plant_5"]}

        result = repr(self.plantation)
        expected = ("Size: 5\n"
                    "Workers: worker_1, worker_2, worker_3")
        self.assertEqual(expected, result)


if __name__ == '__main__':
    main()
from project.plantation import Plantation
