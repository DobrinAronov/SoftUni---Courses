from project.second_hand_car import SecondHandCar
from unittest import TestCase, main


class TestSecondHandCar(TestCase):
    def setUp(self) -> None:
        self.car = SecondHandCar("Audi", "Sedan", 115000, 50000.500)

    def test_init_type(self):
        self.assertIsInstance(self.car.model, str)
        self.assertIsInstance(self.car.car_type, str)
        self.assertIsInstance(self.car.mileage, int)
        self.assertIsInstance(self.car.price, float)

    def test_init(self):
        self.assertEqual("Audi", self.car.model)
        self.assertEqual("Sedan", self.car.car_type)
        self.assertEqual(115000, self.car.mileage)
        self.assertEqual(50000.500, self.car.price)

    def test_price_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.car.price = 0.9
        self.assertEqual('Price should be greater than 1.0!', str(ex.exception))
        self.assertEqual(50000.500, self.car.price)

    def test_mileage_equal_100_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.car.mileage = 100
        expected = 'Please, second-hand cars only! Mileage must be greater than 100!'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(115000, self.car.mileage)

    def test_mileage_less_100_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.car.mileage = 99
        expected = 'Please, second-hand cars only! Mileage must be greater than 100!'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(115000, self.car.mileage)

    def test_set_promotional_price_unsuccessful_equal_price(self):
        with self.assertRaises(ValueError) as ex:
            self.car.set_promotional_price(50000.500)
        expected = 'You are supposed to decrease the price!'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(50000.500, self.car.price)

    def test_set_promotional_price_unsuccessful_bigger_price(self):
        with self.assertRaises(ValueError) as ex:
            self.car.set_promotional_price(50000.501)
        expected = 'You are supposed to decrease the price!'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(50000.500, self.car.price)

    def test_set_promotional_price_successful(self):
        result = self.car.set_promotional_price(50000.499)
        self.assertEqual('The promotional price has been successfully set.', result)
        self.assertEqual(50000.499, self.car.price)

    def test_need_repair_unsuccessful(self):
        result = self.car.need_repair(25000.251, "some_repair")
        self.assertEqual('Repair is impossible!', result)
        self.assertEqual(50000.500, self.car.price)

    def test_need_repair_successful(self):
        result = self.car.need_repair(25000.249, "some_repair")
        self.assertEqual('Price has been increased due to repair charges.', result)
        self.assertEqual(75000.749, self.car.price)
        self.assertEqual(["some_repair"], self.car.repairs)

    def test___gt__unsuccessful(self):
        other_car = SecondHandCar("Audi", "Combi", 115000, 50000.500)
        result = self.car > other_car
        self.assertEqual('Cars cannot be compared. Type mismatch!', result)

    def test___gt__successful(self):
        other_car = SecondHandCar("Audi", "Sedan", 115000, 50000.499)
        result = self.car > other_car
        self.assertTrue(result)

        other_car = SecondHandCar("Audi", "Sedan", 115000, 50000.501)
        result = self.car > other_car
        self.assertFalse(result)

    def test__str__(self):
        result = str(self.car)
        expected = ("Model Audi | Type Sedan | Milage 115000km\n"
                    "Current price: 50000.50 | Number of Repairs: 0")
        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
