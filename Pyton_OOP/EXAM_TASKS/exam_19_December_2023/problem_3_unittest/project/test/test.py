from unittest import TestCase, main

from project.climbing_robot import ClimbingRobot


class TestClimbingRobot(TestCase):
    def setUp(self) -> None:
        self.robot = ClimbingRobot('Alpine', "memory", 100, 50)

    def object_installed_software(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25},
                                         {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 15}]

    def test_init_type(self):
        self.assertIsInstance(self.robot.category, str)
        self.assertIsInstance(self.robot.part_type, str)
        self.assertIsInstance(self.robot.capacity, int)
        self.assertIsInstance(self.robot.memory, int)
        self.assertIsInstance(self.robot.installed_software, list)

    def test_init(self):
        self.assertEqual('Alpine', self.robot.category)
        self.assertEqual('memory', self.robot.part_type)
        self.assertEqual(100, self.robot.capacity)
        self.assertEqual(50, self.robot.memory)
        self.assertEqual([], self.robot.installed_software)

    def test_category_validation_unsuccessful(self):
        with self.assertRaises(ValueError) as ex:
            self.robot.category = 'Ocean'
        expected = f"Category should be one of ['Mountain', 'Alpine', 'Indoor', 'Bouldering']"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual('Alpine', self.robot.category)

    def test_category_validation_successful(self):
        self.robot.category = 'Indoor'
        self.assertEqual('Indoor', self.robot.category)

    def test_get_used_capacity(self):
        self.object_installed_software()

        result = self.robot.get_used_capacity()
        self.assertEqual(70, result)

    def test_get_available_capacity(self):
        self.object_installed_software()

        result = self.robot.get_available_capacity()
        self.assertEqual(30, result)

    def test_get_used_memory(self):
        self.object_installed_software()

        result = self.robot.get_used_memory()
        self.assertEqual(40, result)

    def test_get_available_memory(self):
        self.object_installed_software()

        result = self.robot.get_available_memory()
        self.assertEqual(10, result)

    def test_install_software_successful(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        result = self.robot.install_software(
            {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 15})
        expected = "Software 'software_2' successfully installed on Alpine part."
        self.assertEqual(expected, result)
        expected_1 = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25},
                      {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 15}]

        self.assertEqual(expected_1, self.robot.installed_software)

    def test_install_software_unsuccessful_not_enough_capacity(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        result = self.robot.install_software(
            {'name': 'software_2', 'capacity_consumption': 76, 'memory_consumption': 15})
        expected = "Software 'software_2' cannot be installed on Alpine part."
        self.assertEqual(expected, result)
        expected_1 = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        self.assertEqual(expected_1, self.robot.installed_software)

    def test_install_software_successful_equal_capacity(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        result = self.robot.install_software(
            {'name': 'software_2', 'capacity_consumption': 75, 'memory_consumption': 15})
        expected = "Software 'software_2' successfully installed on Alpine part."
        self.assertEqual(expected, result)
        expected_1 = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25},
                      {'name': 'software_2', 'capacity_consumption': 75, 'memory_consumption': 15}]

        self.assertEqual(expected_1, self.robot.installed_software)

    def test_install_software_unsuccessful_not_enough_memory(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        result = self.robot.install_software(
            {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 26})
        expected = "Software 'software_2' cannot be installed on Alpine part."
        self.assertEqual(expected, result)
        expected_1 = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        self.assertEqual(expected_1, self.robot.installed_software)

    def test_install_software_successful_equal_memory(self):
        self.robot.installed_software = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25}]
        result = self.robot.install_software(
            {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 25})
        expected = "Software 'software_2' successfully installed on Alpine part."
        self.assertEqual(expected, result)
        expected_1 = [{'name': "software_1", 'capacity_consumption': 25, 'memory_consumption': 25},
                      {'name': 'software_2', 'capacity_consumption': 45, 'memory_consumption': 25}]

        self.assertEqual(expected_1, self.robot.installed_software)


if __name__ == "__main__":
    main()
