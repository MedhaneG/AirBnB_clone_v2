#!/usr/bin/python3
"""Tests for Amenity."""
import unittest
from models.amenity import Amenity

class TestAmenity(unittest.TestCase):
    def test_name(self):
        a = Amenity()
        self.assertEqual(a.name, "")

if __name__ == "__main__":
    unittest.main()
