from unittest import TestCase, main

from project.factory.paint_factory import PaintFactory


class TestPaintFactory(TestCase):
    def setUp(self) -> None:
        self.paint_factory = PaintFactory("factory_name", 20)

    def test_init_type(self):
        self.assertIsInstance(self.paint_factory.name, str)
        self.assertIsInstance(self.paint_factory.capacity, int)
        self.assertIsInstance(self.paint_factory.ingredients, dict)

    def test_init(self):
        self.assertEqual("factory_name", self.paint_factory.name)
        self.assertEqual(20, self.paint_factory.capacity)
        self.assertEqual({}, self.paint_factory.ingredients)

    def test_add_ingredient_invalid_ingradient(self):
        with self.assertRaises(TypeError) as ex:
            self.paint_factory.add_ingredient("black", 5)
        expected = "Ingredient of type black not allowed in PaintFactory"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({}, self.paint_factory.ingredients)

    def test_add_ingredient_invalid_quantity(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}

        with self.assertRaises(ValueError) as ex:
            self.paint_factory.add_ingredient("green", 10)
        expected = "Not enough space in factory"

        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({"yellow": 5, "green": 6}, self.paint_factory.ingredients)

    def test_add_ingredient_successful_add_ingradient_in_exist_color(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        self.paint_factory.add_ingredient("green", 9)

        expected_ingredients = {"yellow": 5, "green": 15}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_add_ingredient_successful_add_ingradient_in_color_which_does_not_exist(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        self.paint_factory.add_ingredient("blue", 9)

        expected_ingredients = {"yellow": 5, "green": 6, "blue": 9}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_remove_ingredient_too_mach_quantity(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        with self.assertRaises(ValueError) as ex:
            self.paint_factory.remove_ingredient("green", 7)

        expected = "Ingredients quantity cannot be less than zero"
        self.assertEqual(expected, str(ex.exception))

        expected_ingredients = {"yellow": 5, "green": 6}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_remove_ingredient_ingredient_does_not_exist(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        with self.assertRaises(KeyError) as ex:
            self.paint_factory.remove_ingredient("red", 3)

        expected = "'No such ingredient in the factory'"
        self.assertEqual(expected, str(ex.exception))

        expected_ingredients = {"yellow": 5, "green": 6}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_remove_ingredient_successful_left_quantity_equal_zero(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        self.paint_factory.remove_ingredient("green", 6)

        expected_ingredients = {"yellow": 5, "green": 0}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_remove_ingredient_successful(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        self.paint_factory.remove_ingredient("yellow", 4)

        expected_ingredients = {"yellow": 1, "green": 6}
        self.assertEqual(expected_ingredients, self.paint_factory.ingredients)

    def test_property_product(self):
        self.paint_factory.ingredients = {"yellow": 5, "green": 6}
        expected = {"yellow": 5, "green": 6}

        self.assertEqual(expected, self.paint_factory.products)

if __name__ == "__main__":
    main()