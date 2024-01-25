#!/usr/bin/python3
"""Tests for Review."""
import unittest
from models.review import Review

class TestReview(unittest.TestCase):
    def test_attrs(self):
        r = Review()
        self.assertEqual(r.text, "")
        self.assertEqual(r.place_id, "")

if __name__ == "__main__":
    unittest.main()
