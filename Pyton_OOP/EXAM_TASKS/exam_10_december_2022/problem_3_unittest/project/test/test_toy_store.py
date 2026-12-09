from project.toy_store import ToyStore
from unittest import TestCase, main

class TestToyStore(TestCase):
    def setUp(self) -> None:
        self.store = ToyStore()

    def test_init(self):
        expect = {
            "A": None,
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }

        self.assertEqual(expect, self.store.toy_shelf)

    def test_add_toy_shelf_does_not_exist(self):
        with self.assertRaises(Exception) as ex:
            self.store.add_toy("R", "test_name")
        self.assertEqual("Shelf doesn't exist!", str(ex.exception))

    def test_add_toy_shelf_and_toy_name_already_exist(self):
        self.store.toy_shelf["B"] = "test_name"
        with self.assertRaises(Exception) as ex:
            self.store.add_toy("B", "test_name")
        self.assertEqual("Toy is already in shelf!", str(ex.exception))

    def test_add_toy_shelf_and_toy_name_is_not_none(self):
        self.store.toy_shelf["B"] = "test_name"
        with self.assertRaises(Exception) as ex:
            self.store.add_toy("B", "other_name")
        self.assertEqual("Shelf is already taken!", str(ex.exception))

    def test_add_toy_successful(self):
        result = self.store.add_toy("B", "test_name")
        expected = "Toy:test_name placed successfully!"
        self.assertEqual(expected, result)
        expect_1 = {
            "A": None,
            "B": "test_name",
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }

        self.assertEqual(expect_1, self.store.toy_shelf)

    def test_remove_toy_shelf_does_not_exist(self):
        with self.assertRaises(Exception) as ex:
            self.store.remove_toy("R", "test_name")
        self.assertEqual("Shelf doesn't exist!", str(ex.exception))

    def test_remove_toy_different_toy_name(self):
        self.store.toy_shelf["D"] = "test_name"
        with self.assertRaises(Exception) as ex:
            self.store.remove_toy("D", "other_name")
        self.assertEqual("Toy in that shelf doesn't exists!", str(ex.exception))

    def test_remove_toy_successful(self):
        self.store.toy_shelf["G"] = "test_name"
        result = self.store.remove_toy("G", "test_name")
        expected = "Remove toy:test_name successfully!"
        self.assertEqual(expected, result)
        expect = {
            "A": None,
            "B": None,
            "C": None,
            "D": None,
            "E": None,
            "F": None,
            "G": None,
        }

        self.assertEqual(expect, self.store.toy_shelf)


if __name__ == "__main__":
    main()