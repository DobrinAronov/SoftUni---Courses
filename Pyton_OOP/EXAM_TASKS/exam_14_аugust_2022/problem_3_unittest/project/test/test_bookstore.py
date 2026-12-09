from project.bookstore import Bookstore
from unittest import TestCase, main


class TestBookstore(TestCase):
    def setUp(self) -> None:
        self.store = Bookstore(120)

    def test_init(self):
        self.assertIsInstance(self.store.books_limit, int)
        self.assertEqual(120, self.store.books_limit)
        self.assertEqual({}, self.store.availability_in_store_by_book_titles)
        self.assertEqual(0, self.store._Bookstore__total_sold_books)

    def test_total_sold_books_property(self):
        self.store._Bookstore__total_sold_books = 12
        self.assertEqual(12, self.store.total_sold_books)

    def test_books_limit_is_zero_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.store.books_limit = 0
        self.assertEqual("Books limit of 0 is not valid", str(ex.exception))
        self.assertEqual(120, self.store.books_limit)

    def test_books_limit_is_negative_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.store.books_limit = -1
        self.assertEqual("Books limit of -1 is not valid", str(ex.exception))
        self.assertEqual(120, self.store.books_limit)

    def test_books_limit_successful(self):
        self.store.books_limit = 150
        self.assertEqual(150, self.store._Bookstore__books_limit)

    def test__len__method(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34, "book_name_3": 64}
        result = len(self.store)
        self.assertEqual(116, result)

    def test_receive_book_not_enough_space(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34, "book_name_3": 74}
        with self.assertRaises(Exception) as ex:
            self.store.receive_book("book_name_4", 118)
        expected = "Books limit is reached. Cannot receive more books!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({"book_name_1": 18, "book_name_2": 34, "book_name_3": 74},
                         self.store.availability_in_store_by_book_titles)

    def test_receive_book_book_name_does_not_exist(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        result = self.store.receive_book("book_name_3", 64)
        expected = {"book_name_1": 18, "book_name_2": 34, "book_name_3": 64}
        self.assertEqual(expected, self.store.availability_in_store_by_book_titles)
        result_expected = "64 copies of book_name_3 are available in the bookstore."
        self.assertEqual(result_expected, result)

    def test_receive_book_added_copies(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        result = self.store.receive_book("book_name_2", 10)
        expected = "44 copies of book_name_2 are available in the bookstore."
        self.assertEqual(expected, result)
        expected_dict = {"book_name_1": 18, "book_name_2": 44}
        self.assertEqual(expected_dict, self.store.availability_in_store_by_book_titles)

    def test_sell_book_book_does_not_exist(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        with self.assertRaises(Exception) as ex:
            self.store.sell_book("book_name_3", 64)
        self.assertEqual("Book book_name_3 doesn't exist!", str(ex.exception))
        self.assertEqual({"book_name_1": 18, "book_name_2": 34}, self.store.availability_in_store_by_book_titles)

    def test_sell_book_not_enough_copies(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 14}
        with self.assertRaises(Exception) as ex:
            self.store.sell_book("book_name_2", 15)
        expected = "book_name_2 has not enough copies to sell. Left: 14"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual({"book_name_1": 18, "book_name_2": 14}, self.store.availability_in_store_by_book_titles)

    def test_sell_book_successful(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        result = self.store.sell_book("book_name_1", 17)
        self.assertEqual(17, self.store.total_sold_books)
        self.assertEqual({"book_name_1": 1, "book_name_2": 34}, self.store.availability_in_store_by_book_titles)
        expected = "Sold 17 copies of book_name_1"
        self.assertEqual(expected, result)

    def test_sell_book_successful_zero_copy_left(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        result = self.store.sell_book("book_name_1", 18)
        self.assertEqual(18, self.store.total_sold_books)
        self.assertEqual({"book_name_1": 0, "book_name_2": 34}, self.store.availability_in_store_by_book_titles)
        expected = "Sold 18 copies of book_name_1"
        self.assertEqual(expected, result)

    def test__str__method(self):
        self.store.availability_in_store_by_book_titles = {"book_name_1": 18, "book_name_2": 34}
        self.store.sell_book("book_name_1", 17)
        result = str(self.store)
        expected = "Total sold books: 17\nCurrent availability: 35\n - book_name_1: 1 copies\n - book_name_2: 34 copies"
        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
