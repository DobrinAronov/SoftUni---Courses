from project.tennis_player import TennisPlayer
from unittest import TestCase, main


class TestTennisPlayer(TestCase):
    def setUp(self) -> None:
        self.player = TennisPlayer("Grisho", 26, 123.47)

    def test_init_type(self):
        self.assertIsInstance(self.player.name, str)
        self.assertIsInstance(self.player.age, int)
        self.assertIsInstance(self.player.points, float)

    def test_init(self):
        self.assertEqual("Grisho", self.player.name)
        self.assertEqual(26, self.player.age)
        self.assertEqual(123.47, self.player.points)

    def test_len_name_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.player.name = "Ed"
        self.assertEqual("Name should be more than 2 symbols!", str(ex.exception))
        self.assertEqual("Grisho", self.player.name)

        with self.assertRaises(ValueError) as ex:
            self.player.name = "E"
        self.assertEqual("Name should be more than 2 symbols!", str(ex.exception))
        self.assertEqual("Grisho", self.player.name)

    def test_age_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.player.age = 17
        self.assertEqual("Players must be at least 18 years of age!", str(ex.exception))
        self.assertEqual(26, self.player.age)

    def test_add_new_win_successful(self):
        self.player.wins = ["Wimbledon"]
        self.player.add_new_win("Roland Garos")
        self.assertEqual(["Wimbledon", "Roland Garos"], self.player.wins)

    def test_add_new_win_unsuccessful(self):
        self.player.wins = ["Wimbledon"]
        result = self.player.add_new_win("Wimbledon")
        expected = "Wimbledon has been already added to the list of wins!"
        self.assertEqual(expected, result)
        self.assertEqual(["Wimbledon"], self.player.wins)

    def test__lt__less(self):
        self.other_player = TennisPlayer("Djokovic", 28, 123.48)
        result = self.player < self.other_player
        self.assertEqual('Djokovic is a top seeded player and he/she is better than Grisho', result)

    def test__lt__great(self):
        self.other_player = TennisPlayer("Djokovic", 28, 123.46)
        result = self.player < self.other_player
        self.assertEqual('Grisho is a better player than Djokovic', result)

    def test__str__(self):
        self.player.wins = ["Wimbledon", "Roland Garos"]
        result = str(self.player)
        expected = f"Tennis Player: Grisho\n" \
                   f"Age: 26\n" \
                   f"Points: 123.5\n" \
                   f"Tournaments won: Wimbledon, Roland Garos"

        self.assertEqual(expected, result)


if __name__ == "__main__":
    main()
