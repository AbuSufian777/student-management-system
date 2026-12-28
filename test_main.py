import json
import os
import tempfile
import unittest
from unittest.mock import patch

import main
from main import load_students, valid_cgpa


class ValidCgpaTest(unittest.TestCase):
    def test_valid_values(self):
        self.assertTrue(valid_cgpa(0.0))
        self.assertTrue(valid_cgpa(3.75))
        self.assertTrue(valid_cgpa(4.0))

    def test_out_of_range(self):
        self.assertFalse(valid_cgpa(-0.1))
        self.assertFalse(valid_cgpa(4.1))

    def test_not_a_number(self):
        self.assertFalse(valid_cgpa(float("nan")))
        self.assertFalse(valid_cgpa(float("inf")))


class LoadStudentsTest(unittest.TestCase):
    def test_skips_malformed_records(self):
        records = [
            {"id": "1", "name": "Sufian", "department": "CSE", "cgpa": 3.75},
            "not a student",
            {"id": "2", "name": "Missing department", "cgpa": 3.5},
            {"id": "3", "name": "Bad CGPA", "department": "CSE", "cgpa": "high"},
            {"id": "4", "name": "Too high", "department": "CSE", "cgpa": 4.5},
        ]
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "students.json")
            with open(path, "w") as file:
                json.dump(records, file)
            with patch.object(main, "DATA_FILE", path):
                students = load_students()
        self.assertEqual([student["id"] for student in students], ["1"])

    def test_skips_duplicate_ids_and_strips_fields(self):
        records = [
            {"id": " 1 ", "name": " Sufian ", "department": " CSE ", "cgpa": 3.75},
            {"id": "1", "name": "Copy", "department": "CSE", "cgpa": 3.5},
        ]
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "students.json")
            with open(path, "w") as file:
                json.dump(records, file)
            with patch.object(main, "DATA_FILE", path):
                students = load_students()
        self.assertEqual(students, [{
            "id": "1",
            "name": "Sufian",
            "department": "CSE",
            "cgpa": 3.75,
        }])


if __name__ == "__main__":
    unittest.main()
