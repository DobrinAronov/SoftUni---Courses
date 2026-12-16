from project.movie import Movie
from unittest import TestCase, main


class TestMovie(TestCase):
    def setUp(self) -> None:
        self.movie = Movie("film_name", 1991, 5.78)

    def test_init(self):
        self.assertIsInstance(self.movie.name, str)
        self.assertIsInstance(self.movie.year, int)
        self.assertIsInstance(self.movie.rating, float)

        self.assertEqual("film_name", self.movie.name)
        self.assertEqual(1991, self.movie.year)
        self.assertEqual(5.78, self.movie.rating)
        self.assertEqual([], self.movie.actors)

    def test_name_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.movie.name = ""
        self.assertEqual("Name cannot be an empty string!", str(ex.exception))
        self.assertEqual("film_name", self.movie.name)

    def test_year_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.movie.year = 1886
        self.assertEqual("Year is not valid!", str(ex.exception))
        self.assertEqual(1991, self.movie.year)

    def test_add_actor_when_actor_already_exist(self):
        self.movie.actors = ["actor_1", "actor_2"]
        result = self.movie.add_actor("actor_1")
        expected = "actor_1 is already added in the list of actors!"
        self.assertEqual(expected, result)
        self.assertEqual(["actor_1", "actor_2"], self.movie.actors)

    def test_add_actor_when_actor_does_not_exist(self):
        self.movie.actors = ["actor_1", "actor_2"]
        self.movie.add_actor("actor_3")
        expected = ["actor_1", "actor_2", "actor_3"]
        self.assertEqual(expected, self.movie.actors)

    def test__gt__self_greater(self):
        self.other_move = Movie("other_name", 1975, 5.77)
        result = self.movie > self.other_move
        expected = '"film_name" is better than "other_name"'
        self.assertEqual(expected, result)

    def test__gt__other_greater(self):
        self.other_move = Movie("other_name", 1975, 5.79)
        result = self.movie > self.other_move
        expected = '"other_name" is better than "film_name"'
        self.assertEqual(expected, result)

    def test__repr__method(self):
        self.movie.actors = ["actor_1", "actor_2"]
        result = repr(self.movie)
        expected = ("Name: film_name\n"
                    "Year of Release: 1991\n"
                    "Rating: 5.78\n"
                    "Cast: actor_1, actor_2")
        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
