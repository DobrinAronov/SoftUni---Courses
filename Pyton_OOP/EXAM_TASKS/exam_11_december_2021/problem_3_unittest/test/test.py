from project.team import Team
from unittest import TestCase, main


class TeamTest(TestCase):
    def setUp(self) -> None:
        self.team = Team("TestName")

    def test_init(self):
        self.assertIsInstance(self.team.name, str)
        self.assertIsInstance(self.team.members, dict)
        self.assertEqual(self.team.name, "TestName")
        self.assertEqual(self.team.members, {})

    def test_name_validation_unsuccessful(self):
        with self.assertRaises(ValueError) as ex:
            self.team.name = "Test_Name1"
        expected = "Team Name can contain only letters!"
        self.assertEqual(str(ex.exception), expected)
        self.assertEqual(self.team._Team__name, "TestName")

    def test_name_validation_empty_string(self):
        with self.assertRaises(ValueError) as ex:
            self.team.name = ""
        expected = "Team Name can contain only letters!"
        self.assertEqual(str(ex.exception), expected)
        self.assertEqual(self.team._Team__name, "TestName")

    def test_name_validation_successful(self):
        self.team.name = "OtherName"
        self.assertEqual("OtherName", self.team.name)

    def test_add_members(self):
        self.team.members = {"name_1": 18}
        result = self.team.add_member(**{"name_1": 22, "name_2": 26})
        expected_result = "Successfully added: name_2"
        self.assertEqual(result, expected_result)

        expected_members = {'name_1': 18, 'name_2': 26}
        self.assertEqual(expected_members, self.team.members)

    def test_remove_members_name_does_not_exist(self):
        self.team.members = {"name_1": 18, "name_2": 24}
        result = self.team.remove_member("name_3")
        expected = "Member with name name_3 does not exist"
        self.assertEqual(result, expected)
        self.assertEqual(self.team.members, {"name_1": 18, "name_2": 24})

    def test_remove_members_successful(self):
        self.team.members = {"name_1": 18, "name_2": 27}
        result = self.team.remove_member("name_1")
        expected = "Member name_1 removed"
        self.assertEqual(result, expected)
        self.assertEqual({"name_2": 27}, self.team.members)

    def test__gt__method_self_greater(self):
        self.team.members = {"name_1": 18, "name_2": 29}
        self.other_team = Team("OtherName")
        self.other_team.members = {"name_3": 28}
        result = self.team > self.other_team
        self.assertTrue(result)

    def test__gt__method_other_greater(self):
        self.team.members = {"name_1": 18, "name_2": 22}
        self.other_team = Team("OtherName")
        self.other_team.members = {"name_3": 30, "name_4": 31, "name_5": 27}
        result = self.team > self.other_team
        self.assertFalse(result)

    def test__gt__method_equal_members(self):
        self.team.members = {"name_1": 18, "name_2": 22}
        self.other_team = Team("OtherName")
        self.other_team.members = {"name_3": 30, "name_4": 31}
        result = self.team > self.other_team
        self.assertFalse(result)

    def test__len__method_self_less(self):
        self.team.members = {"name_1": 18, "name_2": 27}
        result = len(self.team)
        self.assertEqual(result, 2)

        self.team.members = {}
        result = len(self.team)
        self.assertEqual(result, 0)

    def test__add__method(self):
        self.team.members = {"name_1": 18, "name_2": 29}
        self.other_team = Team("OtherName")
        self.other_team.members = {"name_3": 19, "name_4": 31, "name_5": 32}

        new_team = self.team.__add__(self.other_team)
        self.assertEqual(new_team.name, "TestNameOtherName")
        expected_new_team_members = {"name_1": 18, "name_2": 29, "name_3": 19, "name_4": 31, "name_5": 32}
        self.assertEqual(new_team.members, expected_new_team_members)

        result = self.team.__add__(self.other_team)
        self.assertIsInstance(result, Team)

    def test__str__method(self):
        self.team.members = {"name_3": 18, "name_1": 26, "name_2": 18}
        result = str(self.team)
        expected = ("Team name: TestName\n"
                    "Member: name_1 - 26-years old\n"
                    "Member: name_2 - 18-years old\n"
                    "Member: name_3 - 18-years old")
        self.assertEqual(result, expected)


if __name__ == '__main__':
    main()
