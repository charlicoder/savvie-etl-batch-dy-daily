import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from lib.utils import DataType


class TestDataType(unittest.TestCase):
    def test_int(self):
        self.assertEqual(1, 1)
        self.assertEqual(0, 0)
        self.assertEqual(-1, -1)
        self.assertEqual(1 + 1, 2)

    def test_float(self):
        self.assertEqual(1.0, 1.0)
        self.assertEqual(0.0, 0.0)
        self.assertEqual(-1.0, -1.0)
        self.assertEqual(1.0 + 1.0, 2.0)

    def test_str(self):
        self.assertEqual("1", "1")
        self.assertEqual("0", "0")
        self.assertEqual("-1", "-1")
        self.assertEqual("1" + "1", "11")

    def test_list(self):
        self.assertEqual([1], [1])
        self.assertEqual([0], [0])
        self.assertEqual([-1], [-1])
        self.assertEqual([1] + [1], [1, 1])

    def test_tuple(self):
        self.assertEqual((1,), (1,))
        self.assertEqual((0,), (0,))
        self.assertEqual((-1,), (-1,))
        self.assertEqual((1,) + (1,), (1, 1))

    def test_dict(self):
        self.assertEqual({"a": 1}, {"a": 1})
        self.assertEqual({"b": 0}, {"b": 0})
        self.assertEqual({"c": -1}, {"c": -1})
        # self.assertEqual({"d": 1} + {"d": 1}, {"d": 1, "d": 1})

    def test_type_banner(self):
        self.assertEqual(DataType.BANNER.value, "banner")


if __name__ == "__main__":
    unittest.main()
