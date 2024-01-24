#!/usr/bin/python3
"""Tests for Place."""
import unittest
from models.place import Place

class TestPlace(unittest.TestCase):
    def test_attrs(self):
        p = Place()
        self.assertEqual(p.name, "")
        self.assertEqual(p.number_rooms, 0)

if __name__ == "__main__":
    unittest.main()
