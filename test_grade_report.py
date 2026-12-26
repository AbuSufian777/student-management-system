import unittest

from grade_report import grade_and_point, student_report


class TestGradeReport(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(grade_and_point(100), ("A+", 4.0))
        self.assertEqual(grade_and_point(90), ("A+", 4.0))
        self.assertEqual(grade_and_point(80), ("A", 3.75))
        self.assertEqual(grade_and_point(70), ("B", 3.0))
        self.assertEqual(grade_and_point(60), ("C", 2.5))
        self.assertEqual(grade_and_point(50), ("D", 2.0))
        self.assertEqual(grade_and_point(49), ("F", 0.0))
        self.assertEqual(grade_and_point(0), ("F", 0.0))

    def test_student_report(self):
        report = student_report(
            "Sufian",
            {"Math": 92, "English": 85, "Programming": 78},
        )
        self.assertEqual(report["name"], "Sufian")
        self.assertEqual(report["total"], 255.0)
        self.assertEqual(report["average"], 85.0)
        self.assertEqual(report["gpa"], 3.58)
        self.assertEqual(report["overall_grade"], "A")
        self.assertEqual(report["highest_subject"], "Math")
        self.assertEqual(report["highest_mark"], 92.0)
        self.assertEqual(report["lowest_subject"], "Programming")
        self.assertEqual(report["lowest_mark"], 78.0)
        self.assertEqual(report["subjects"]["Math"]["grade"], "A+")

    def test_single_subject(self):
        report = student_report("Rahim", {"Physics": 45})
        self.assertEqual(report["average"], 45.0)
        self.assertEqual(report["gpa"], 0.0)
        self.assertEqual(report["highest_subject"], "Physics")
        self.assertEqual(report["lowest_subject"], "Physics")

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            student_report("", {"Math": 80})
        with self.assertRaises(ValueError):
            student_report("Sufian", {})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": 101})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": -1})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": "80"})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": True})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"": 80})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": float("nan")})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": float("inf")})
        with self.assertRaises(ValueError):
            student_report("Sufian", {"Math": 80, " Math ": 90})


if __name__ == "__main__":
    unittest.main()
