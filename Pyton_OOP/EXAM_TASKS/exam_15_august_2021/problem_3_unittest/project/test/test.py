from project.pet_shop import PetShop
from unittest import TestCase, main


class TestPetShop(TestCase):
    def setUp(self) -> None:
        self.shop = PetShop("Shop_name")

    def test_init(self):
        self.assertIsInstance(self.shop.name, str)
        self.assertIsInstance(self.shop.food, dict)
        self.assertIsInstance(self.shop.pets, list)

        self.assertEqual("Shop_name", self.shop.name)
        self.assertEqual({}, self.shop.food)
        self.assertEqual([], self.shop.pets)

    def test_add_food_negative_quantity(self):
        with self.assertRaises(ValueError) as ex:
            self.shop.add_food("food_1", -125.547)
        expected = 'Quantity cannot be equal to or less than 0'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({}, self.shop.food)

    def test_add_food_name_of_food_does_not_exist(self):
        result = self.shop.add_food("food_1", 350.478)
        expected = "Successfully added 350.48 grams of food_1."
        self.assertEqual(expected, result)
        self.assertEqual({"food_1": 350.478}, self.shop.food)

    def test_add_food_name_of_food_exist(self):
        self.shop.food = {"food_1": 350.475, "food_2": 512.784}
        result = self.shop.add_food("food_1", 467.845)
        expected = "Successfully added 467.85 grams of food_1."
        self.assertEqual(expected, result)

        expected_food = {'food_1': 818.32, 'food_2': 512.784}
        self.assertEqual(expected_food, self.shop.food)

    def test_add_pet_name_of_pet_already_exist(self):
        self.shop.pets = ["pet_1", "pet_2"]
        with self.assertRaises(Exception) as ex:
            self.shop.add_pet("pet_1")
        expected = "Cannot add a pet with the same name"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(["pet_1", "pet_2"], self.shop.pets)

    def test_add_pet_name_of_pet_does_not_exist(self):
        self.shop.pets = ["pet_1", "pet_2"]
        result = self.shop.add_pet("pet_3")
        expected = "Successfully added pet_3."

        self.assertEqual(expected, result)
        self.assertEqual(["pet_1", "pet_2", "pet_3"], self.shop.pets)

    def test_feed_pet_name_of_pet_does_not_exist(self):
        self.shop.pets = ["pet_1", "pet_2"]
        self.shop.food = {"food_1": 350.475, "food_2": 512.784}
        with self.assertRaises(Exception) as ex:
            self.shop.feed_pet("food_1", "pet_3")
        expected = "Please insert a valid pet name"
        self.assertEqual(expected, str(ex.exception))

        self.assertEqual(["pet_1", "pet_2"], self.shop.pets)
        self.assertEqual({"food_1": 350.475, "food_2": 512.784}, self.shop.food)

    def test_feed_pet_name_of_food_does_not_exist(self):
        self.shop.pets = ["pet_1", "pet_2"]
        self.shop.food = {"food_1": 350.475, "food_2": 512.784}

        result = self.shop.feed_pet("food_3", "pet_1")
        expected = 'You do not have food_3'
        self.assertEqual(expected, result)

        self.assertEqual(["pet_1", "pet_2"], self.shop.pets)
        self.assertEqual({"food_1": 350.475, "food_2": 512.784}, self.shop.food)

    def test_feed_pet_name_not_enough_food(self):
        self.shop.pets = ["pet_1", "pet_2"]
        self.shop.food = {"food_1": 99.475, "food_2": 512.784}

        result = self.shop.feed_pet("food_1", "pet_1")
        expected = "Adding food..."
        self.assertEqual(expected, result)

        self.assertEqual(["pet_1", "pet_2"], self.shop.pets)
        self.assertEqual({"food_1": 1099.475, "food_2": 512.784}, self.shop.food)

    def test_feed_pet_successful(self):
        self.shop.pets = ["pet_1", "pet_2"]
        self.shop.food = {"food_1": 350.000, "food_2": 512.784}

        result = self.shop.feed_pet("food_1", "pet_1")
        expected = "pet_1 was successfully fed"
        self.assertEqual(expected, result)

        self.assertEqual(["pet_1", "pet_2"], self.shop.pets)
        self.assertEqual({"food_1": 250.0, "food_2": 512.784}, self.shop.food)

    def test_repr__method(self):
        self.shop.pets = ["pet_1", "pet_2"]
        result = repr(self.shop)
        expected = f'Shop Shop_name:\n' \
                   f'Pets: pet_1, pet_2'

        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
