"""Tests for the Travel Planner menu and itinerary."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import planner


class PlannerTests(unittest.TestCase):
    def test_search_by_name_region_and_code(self):
        for query, expected in [
            ("  musCAT ", ["D01"]),
            ("dhofar", ["D03"]),
            ("d04", ["D04"]),
            ("Al Dakhiliyah", ["D02"]),
            ("unknown", []),
        ]:
            with self.subTest(query=query):
                self.assertEqual(planner.search_destinations(query), expected)

    def test_five_day_trip(self):
        stops = []
        self.assertTrue(planner.add_trip(stops, " d01 ", 2))
        self.assertTrue(planner.add_trip(stops, "D02", 3))
        self.assertEqual(planner.trip_summary(stops), (110, 5))

    def test_change_muscat_and_remove_nizwa(self):
        stops = []
        planner.add_trip(stops, "D01", 2)
        planner.add_trip(stops, "D02", 3)
        self.assertTrue(planner.update_trip(stops, 0, 4))
        self.assertTrue(planner.remove_trip(stops, 1))
        self.assertEqual(stops, [{"code": "D01", "days": 4}])
        self.assertEqual(planner.trip_summary(stops), (100, 4))

    def test_invalid_changes_leave_itinerary_unchanged(self):
        stops = [{"code": "D01", "days": 2}]
        self.assertFalse(planner.add_trip(stops, "D99", 1))
        self.assertFalse(planner.add_trip(stops, "D02", 0))
        self.assertFalse(planner.update_trip(stops, 0, -1))
        for index in (-1, 1):
            self.assertFalse(planner.update_trip(stops, index, 3))
            self.assertFalse(planner.remove_trip(stops, index))
        self.assertEqual(stops, [{"code": "D01", "days": 2}])

    def test_empty_itinerary(self):
        self.assertEqual(planner.trip_summary([]), (0, 0))
        with redirect_stdout(io.StringIO()) as output:
            planner.display_itinerary([])
        self.assertIn("Your itinerary is empty.", output.getvalue())

    def test_recent_and_unique_destinations(self):
        stops = []
        for code in ("D03", "D01", "D02", "D01"):
            planner.add_trip(stops, code, 1)
        with redirect_stdout(io.StringIO()) as output:
            planner.display_itinerary(stops)
        lines = output.getvalue().splitlines()
        self.assertIn("Recent trips: Muscat, Nizwa, Muscat", lines)
        self.assertIn("Unique destinations: Muscat, Nizwa, Salalah", lines)

    def test_menu_recovers_from_non_numeric_duration(self):
        choices = ["3", "D01", "three", "3", "D01", "2", "7", "8"]
        with patch("builtins.input", side_effect=choices):
            with redirect_stdout(io.StringIO()) as output:
                planner.main()
        self.assertIn("Please enter a valid number.", output.getvalue())
        self.assertIn("Total cost: 50 OMR", output.getvalue())
        self.assertIn("Total duration: 2 days", output.getvalue())


if __name__ == "__main__":
    unittest.main()
