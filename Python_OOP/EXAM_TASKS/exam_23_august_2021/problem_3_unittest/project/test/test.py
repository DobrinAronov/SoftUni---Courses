from project.library import Library
from unittest import TestCase, main


class TestLibrary(TestCase):
    def setUp(self) -> None:
        self.lib = Library("Lib_name")

    def test_init_type(self):
        self.assertIsInstance(self.lib.name, str)
        self.assertIsInstance(self.lib.books_by_authors, dict)
        self.assertIsInstance(self.lib.readers, dict)

    def test_init(self):
        self.assertEqual("Lib_name", self.lib.name)
        self.assertEqual({}, self.lib.books_by_authors)
        self.assertEqual({}, self.lib.readers)

    def test_name_validation_unsuccessful(self):
        with self.assertRaises(ValueError) as ex:
            self.lib.name = ""
        expected = "Name cannot be empty string!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual("Lib_name", self.lib.name)

    def test_name_validation_successful(self):
        self.lib.name = "Other_name"
        self.assertEqual("Other_name", self.lib.name)

    def test_add_book_unsuccessful(self):
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.lib.add_book("author_1", "book_2")
        expected = {"author_1": ["book_1", "book_2"]}
        self.assertEqual(expected, self.lib.books_by_authors)

    def test_add_book_author_exist_book_does_not_exist(self):
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.lib.add_book("author_1", "book_3")
        expected = {"author_1": ["book_1", "book_2", "book_3"]}
        self.assertEqual(expected, self.lib.books_by_authors)

    def test_add_book_author_does_not_exist(self):
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.lib.add_book("author_2", "book_3")
        expected = {"author_1": ["book_1", "book_2"], "author_2": ["book_3"]}
        self.assertEqual(expected, self.lib.books_by_authors)

    def test_add_reader_unsuccessful(self):
        self.lib.readers = {"reader_1": [{"author_1": "book_1"}]}
        result = self.lib.add_reader("reader_1")
        expected = "reader_1 is already registered in the Lib_name library."
        self.assertEqual(expected, result)

        expected_readers = {"reader_1": [{"author_1": "book_1"}]}
        self.assertEqual(expected_readers, self.lib.readers)

    def test_add_reader_successful(self):
        self.lib.readers = {"reader_1": [{"author_1": "book_1"}]}
        self.lib.add_reader("reader_2")

        expected_readers = {"reader_1": [{"author_1": "book_1"}], "reader_2": []}
        self.assertEqual(expected_readers, self.lib.readers)

    def test_rent_book_reader_does_not_exist(self):
        self.lib.readers = {"reader_1": [{"author_1": "book_1"}]}
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}

        result = self.lib.rent_book("reader_2", "author_1", "book_1")

        expected = "reader_2 is not registered in the Lib_name Library."
        self.assertEqual(expected, result)

        expected_readers = {"reader_1": [{"author_1": "book_1"}]}
        self.assertEqual(expected_readers, self.lib.readers)

        expected_books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.assertEqual(expected_books_by_authors, self.lib.books_by_authors)

    def test_rent_book_author_does_not_exist(self):
        self.lib.readers = {"reader_1": [{"author_1": "book_1"}]}
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}

        result = self.lib.rent_book("reader_1", "author_2", "book_1")
        expected = "Lib_name Library does not have any author_2's books."
        self.assertEqual(expected, result)

        expected_readers = {"reader_1": [{"author_1": "book_1"}]}
        self.assertEqual(expected_readers, self.lib.readers)

        expected_books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.assertEqual(expected_books_by_authors, self.lib.books_by_authors)

    def test_rent_book_book_does_not_exist(self):
        self.lib.readers = {"reader_1": [{"author_1": "book_1"}]}
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}

        result = self.lib.rent_book("reader_1", "author_1", "book_3")
        expected = """Lib_name Library does not have author_1's "book_3"."""
        self.assertEqual(expected, result)

        expected_readers = {"reader_1": [{"author_1": "book_1"}]}
        self.assertEqual(expected_readers, self.lib.readers)

        expected_books_by_authors = {"author_1": ["book_1", "book_2"]}
        self.assertEqual(expected_books_by_authors, self.lib.books_by_authors)

    def test_rent_book_successful(self):
        self.lib.readers = {"reader_1": [{"author_2": "book_3"}]}
        self.lib.books_by_authors = {"author_1": ["book_1", "book_2"]}

        self.lib.rent_book("reader_1", "author_1", "book_1")

        expected_readers = {"reader_1": [{"author_2": "book_3"}, {"author_1": "book_1"}]}
        self.assertEqual(expected_readers, self.lib.readers)

        expected_books_by_authors = {"author_1": ["book_2"]}
        self.assertEqual(expected_books_by_authors, self.lib.books_by_authors)

if __name__ == "__main__":
    main()
