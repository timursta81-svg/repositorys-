import unittest
from solution import is_even, count_even


class EvenTests(unittest.TestCase):
    def test_even_number(self):
        self.assertTrue(is_even(4))

    def test_odd_number(self):
        self.assertFalse(is_even(5))

    def test_zero(self):
        self.assertTrue(is_even(0))

    def test_negative_even(self):
        self.assertTrue(is_even(-4))

    def test_negative_odd(self):
        self.assertFalse(is_even(-3))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            is_even("hello")

    def test_count_even(self):
        self.assertEqual(count_even([1, 2, 3, 4, 6]), 3)


if __name__ == "__main__":
    unittest.main()
