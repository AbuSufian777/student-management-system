import unittest

from main import valid_cgpa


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


if __name__ == "__main__":
    unittest.main()
