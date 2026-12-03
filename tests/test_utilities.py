import unittest
from utilities import calculate, convert, count_text

class UtilitiesTest(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(calculate("12 × 3"), "36")
        self.assertEqual(calculate("25 / 5"), "5")
        self.assertEqual(calculate("-2 + 4"), "2")
        for bad in ("1 / 0", "__import__('os')", "1+2+3"):
            with self.assertRaises(ValueError):
                calculate(bad)

    def test_count(self):
        self.assertEqual(count_text("one two\nthree"), (3, 13, 2))
        self.assertEqual(count_text(""), (0, 0, 0))

    def test_conversion(self):
        self.assertEqual(convert("5 km to m"), "5000 m")
        self.assertEqual(convert("25 c to f"), "77 f")
        self.assertEqual(convert("1 kg to g"), "1000 g")
        for bad in ("5 kg to m", "-1 k to c", "bad"):
            with self.assertRaises(ValueError):
                convert(bad)

if __name__ == "__main__":
    unittest.main()
