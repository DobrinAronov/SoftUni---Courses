from project.soccer_player import SoccerPlayer

from unittest import TestCase, main

class TestSoccerPlayer(TestCase):
    def setUp(self) -> None:
        self.player = SoccerPlayer("test_name", 26, 3, "Barcelona")

    def test_init_type(self):
        self.assertIsInstance(self.player.name, str)
        self.assertIsInstance(self.player.age, int)
        self.assertIsInstance(self.player.goals, int)
        self.assertIsInstance(self.player.team, str)

    def test_init(self):
        self.assertEqual(self.player.name, "test_name")
        self.assertEqual(self.player.age, 26)
        self.assertEqual(self.player.goals, 3)
        self.assertEqual(self.player.team, "Barcelona")

    def test_name_valid(self):
        with self.assertRaises(ValueError) as ex:
            self.player.name = "abcd"
        self.assertEqual(str(ex.exception), "Name should be more than 5 symbols!")
        self.assertEqual("test_name", self.player.name)

        with self.assertRaises(ValueError) as ex:
            self.player.name = "abcde"
        self.assertEqual(str(ex.exception), "Name should be more than 5 symbols!")
        self.assertEqual("test_name", self.player.name)


    def test_age_valid(self):
        with self.assertRaises(ValueError) as ex:
            self.player.age = 15
        self.assertEqual(str(ex.exception), "Players must be at least 16 years of age!")
        self.assertEqual(26, self.player.age)

    def test_goals_valid(self):
        self.player.goals = -5
        self.assertEqual(0, self.player.goals)

    def test_team_valid(self):
        with self.assertRaises(ValueError) as ex:
            self.player.team = "Milan"
        self.assertEqual(str(ex.exception), 'Team must be one of the following: Barcelona, Real Madrid, Manchester United, Juventus, PSG!')
        self.assertEqual("Barcelona", self.player.team)

    def test_change_team_unsuccess(self):
        result = self.player.change_team("Milan")
        self.assertEqual("Invalid team name!", result)

    def test_change_team_success(self):
        result = self.player.change_team("PSG")
        self.assertEqual("Team successfully changed!", result)
        self.assertEqual("PSG", self.player.team)

    def test_new_achievement(self):
        result = self.player.add_new_achievement("Gosho")
        self.assertEqual("Gosho has been successfully added to the achievements collection!", result)
        self.assertEqual(1, self.player.achievements["Gosho"])

        result = self.player.add_new_achievement("Gosho")
        self.assertEqual("Gosho has been successfully added to the achievements collection!", result)
        self.assertEqual(2, self.player.achievements["Gosho"])

    def test_lt(self):
        self.other_player = SoccerPlayer("test_name_1", 25, 2, "PSG")
        result = self.player < self.other_player
        self.assertEqual("test_name is a better goal scorer than test_name_1.", result)
        self.other_player = SoccerPlayer("test_name_1", 25, 4, "PSG")
        result = self.player < self.other_player
        self.assertEqual("test_name_1 is a top goal scorer! S/he scored more than test_name.", result)

if __name__ == '__main__':
    main()
