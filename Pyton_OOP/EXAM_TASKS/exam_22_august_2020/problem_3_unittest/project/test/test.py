from project.student_report_card import StudentReportCard
from unittest import TestCase, main


class TestStudentReportCard(TestCase):
    def setUp(self) -> None:
        self.card = StudentReportCard("student_name", 10)

    def test_init_type(self):
        self.assertIsInstance(self.card.student_name, str)
        self.assertIsInstance(self.card.school_year, int)
        self.assertIsInstance(self.card.grades_by_subject, dict)

    def test_init(self):
        self.assertEqual("student_name", self.card.student_name)
        self.assertEqual(10, self.card.school_year)
        self.assertEqual({}, self.card.grades_by_subject)

    def test_student_name_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.card.student_name = ""
        expected = "Student Name cannot be an empty string!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual("student_name", self.card.student_name)

    def test_school_year_validation_year_less_by_one(self):
        with self.assertRaises(ValueError) as ex:
            self.card.school_year = 0
        expected = "School Year must be between 1 and 12!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(10, self.card.school_year)

    def test_school_year_validation_year_great_by_twelve(self):
        with self.assertRaises(ValueError) as ex:
            self.card.school_year = 13
        expected = "School Year must be between 1 and 12!"
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(10, self.card.school_year)

    def test_school_year_validation_year_equal_to_one(self):
        self.card.school_year = 1
        self.assertEqual(1, self.card.school_year)

    def test_school_year_validation_year_equal_to_twelve(self):
        self.card.school_year = 12
        self.assertEqual(12, self.card.school_year)

    def test_school_year_validation_year_between_one_and_twelve(self):
        self.card.school_year = 8
        self.assertEqual(8, self.card.school_year)

    def test_add_grade_subject_does_not_exist(self):
        self.card.grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25]}
        self.card.add_grade("subject_2", 5.18)

        expected = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25], "subject_2": [5.18]}
        self.assertEqual(expected, self.card.grades_by_subject)

    def test_add_grade_subject_exist(self):
        self.card.grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25]}
        self.card.add_grade("subject_3", 5.18)

        expected = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        self.assertEqual(expected, self.card.grades_by_subject)

    def test_average_grade_by_subject(self):
        self.card.grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        result = self.card.average_grade_by_subject()
        expected = 'subject_1: 4.16\nsubject_3: 4.86'

        self.assertEqual(expected, result)
        expected_grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        self.assertEqual(expected_grades_by_subject, self.card.grades_by_subject)

    def test_average_grade_for_all_subjects(self):
        self.card.grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        result = self.card.average_grade_for_all_subjects()
        expected = 'Average Grade: 4.58'

        self.assertEqual(expected, result)
        expected_grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        self.assertEqual(expected_grades_by_subject, self.card.grades_by_subject)

    def test__repr__method(self):
        self.card.grades_by_subject = {"subject_1": [4.57, 3.75], "subject_3": [4.15, 5.25, 5.18]}
        expected = ("Name: student_name\n"
                    "Year: 10\n"
                    "----------\n"
                    "subject_1: 4.16\n"
                    "subject_3: 4.86\n"
                    "----------\n"
                    "Average Grade: 4.58")
        self.assertEqual(expected, str(self.card))


if __name__ == "__main__":
    main()
