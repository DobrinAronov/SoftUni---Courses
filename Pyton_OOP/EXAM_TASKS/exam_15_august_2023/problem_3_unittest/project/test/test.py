from logging import exception

from project.trip import Trip
from unittest import TestCase, main


class TestTrip(TestCase):
    def setUp(self) -> None:
        self.trip = Trip(10000.500, 2, True)

    def test_init_type(self):
        self.assertIsInstance(self.trip.budget, float)
        self.assertIsInstance(self.trip.travelers, int)
        self.assertIsInstance(self.trip.is_family, bool)

    def test_init(self):
        self.assertEqual(10000.500, self.trip.budget)
        self.assertEqual(2, self.trip.travelers)
        self.assertEqual(True, self.trip.is_family)

    def test_travelers_validation(self):
        with self.assertRaises(ValueError) as ex:
            self.trip.travelers = 0
        expected = 'At least one traveler is required!'
        self.assertEqual(expected, str(ex.exception))
        self.assertEqual(2, self.trip.travelers)

    def test_is_family_validation(self):
        self.trip = Trip(10000.500, 1, True)

        self.assertFalse(self.trip.is_family)
        self.assertEqual(1, self.trip.travelers)

    def test_book_a_trip_unsuccessful_unknown_destination(self):
        result = self.trip.book_a_trip("Romania")
        expected = 'This destination is not in our offers, please choose a new one!'
        self.assertEqual(expected, result)

    def test_book_a_trip_unsuccessful_not_enough_budget(self):
        self.trip.budget = 7499
        result = self.trip.book_a_trip("New Zealand")
        expected = 'Your budget is not enough!'
        self.assertEqual(expected, result)
        self.assertEqual(7499, self.trip.budget)

    def test_book_a_trip_successful_case_family(self):
        result = self.trip.book_a_trip("Bulgaria")
        expected = "Successfully booked destination Bulgaria! Your budget left is 9100.50"
        self.assertEqual(expected, result)
        expected_1 = {'Bulgaria': 900.0}
        self.assertEqual(expected_1, self.trip.booked_destinations_paid_amounts)

    def test_book_a_trip_successful_case_no_family(self):
        self.trip = Trip(10000.500, 1, True)
        result = self.trip.book_a_trip("Bulgaria")
        expected = "Successfully booked destination Bulgaria! Your budget left is 9500.50"
        self.assertEqual(expected, result)
        expected_1 = {'Bulgaria': 500}
        self.assertEqual(expected_1, self.trip.booked_destinations_paid_amounts)

    def test_booking_status_no_booking(self):
        result = self.trip.booking_status()
        expected = "No bookings yet. Budget: 10000.50"
        self.assertEqual(expected, result)
        self.assertEqual(10000.500, self.trip.budget)

    def test_booking_status_successful(self):
        self.trip.travelers = 1
        self.trip.book_a_trip('Bulgaria')
        self.trip.book_a_trip('Australia')
        expected = {'Australia': 5130.0, 'Bulgaria': 450.0}
        self.assertEqual(expected, self.trip.booked_destinations_paid_amounts)

        result = self.trip.booking_status()
        expected_1 = ('Booked Destination: Australia\n'
                      'Paid Amount: 5130.00\n'
                      'Booked Destination: Bulgaria\n'
                      'Paid Amount: 450.00\n'
                      'Number of Travelers: 1\n'
                      'Budget Left: 4420.50')
        self.assertEqual(expected_1, result)
        self.assertEqual(4420.5, self.trip.budget)


if __name__ == "__main__":
    main()


