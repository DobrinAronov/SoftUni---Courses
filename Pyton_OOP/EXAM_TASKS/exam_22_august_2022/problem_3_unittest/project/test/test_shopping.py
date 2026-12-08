from project.shopping_cart import ShoppingCart
from unittest import TestCase, main


class TestShoppingCart(TestCase):
    def setUp(self) -> None:
        self.card = ShoppingCart("TestName", 115.35)

    def test_init_type(self):
        self.assertIsInstance(self.card.shop_name, str)
        self.assertIsInstance(self.card.budget, float)

    def test_init(self):
        self.assertEqual("TestName", self.card.shop_name)
        self.assertEqual(115.35, self.card.budget)
        self.assertEqual({}, self.card.products)

    def test_name_validation_not_start_with_capital_letter(self):
        with self.assertRaises(ValueError) as ex:
            self.card.shop_name = "testName"
        expected = "Shop must contain only letters and must start with capital letter!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual("TestName", self.card.shop_name)

    def test_name_validation_name_not_exist_only_letters(self):
        with self.assertRaises(ValueError) as ex:
            self.card.shop_name = "TestNa4e"
        expected = "Shop must contain only letters and must start with capital letter!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual("TestName", self.card.shop_name)

    def test_name_validation_successful(self):
        self.card.shop_name = "TeStNaMe"
        self.assertEqual("TeStNaMe", self.card._ShoppingCart__shop_name)

    def test_add_to_cart_unsuccessful_price_equal_to_100(self):
        with self.assertRaises(ValueError) as ex:
            self.card.add_to_cart("black caviar", 100.0)
        self.assertEqual("Product black caviar cost too much!", str(ex.exception))
        self.assertEqual({}, self.card.products)

    def test_add_to_cart_unsuccessful_price_great_by_100(self):
        with self.assertRaises(ValueError) as ex:
            self.card.add_to_cart("black caviar", 100.1)
        self.assertEqual("Product black caviar cost too much!", str(ex.exception))
        self.assertEqual({}, self.card.products)

    def test_add_to_cart_successful(self):
        result = self.card.add_to_cart("bread", 1.53)
        expected = "bread product was successfully added to the cart!"
        self.assertEqual(expected, result)
        self.assertEqual({"bread": 1.53}, self.card.products)

    def test_remove_from_cart_product_does_not_exist(self):
        with self.assertRaises(ValueError) as ex:
            self.card.add_to_cart("bread", 1.53)
            self.card.remove_from_cart("butter")
        expected = "No product with name butter in the cart!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({"bread": 1.53}, self.card.products)

    def test_remove_from_cart_successful(self):
        self.card.add_to_cart("bread", 1.53)
        self.card.add_to_cart("butter", 2.28)
        result = self.card.remove_from_cart("bread")
        expected = "Product bread was successfully removed from the cart!"
        self.assertEqual(expected, result)
        self.assertEqual({"butter": 2.28}, self.card.products)

    def test__add__method(self):
        self.card.products = {"bread": 1.53, "butter": 2.28}
        self.other_card = ShoppingCart("OtherName", 123.15)
        self.other_card.products = {"cheese": 7.65, "meat": 8.32}
        self.new_card = self.card.__add__(self.other_card)

        self.assertEqual("TestNameOtherName", self.new_card.shop_name)
        self.assertEqual(238.50, self.new_card.budget)
        expected = {"bread": 1.53, "butter": 2.28, "cheese": 7.65, "meat": 8.32}
        self.assertEqual(expected, self.new_card.products)

    def test_buy_products_unsuccessful(self):
        self.card.products = {"red caviar": 97.12, "black caviar": 98.99}
        with self.assertRaises(ValueError) as ex:
            self.card.buy_products()
        expected = "Not enough money to buy the products! Over budget with 80.76lv!"
        self.assertEqual(expected, str(ex.exception))

    def test_buy_products_successful(self):
        self.card.products = {"bread": 1.53, "butter": 2.28, "cheese": 7.65, "meat": 8.32}
        result = self.card.buy_products()
        expected = 'Products were successfully bought! Total cost: 19.78lv.'
        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
