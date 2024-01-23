#!/usr/bin/python3
"""Tests for State class."""
import unittest
from models.state import State


class TestState(unittest.TestCase):
    def test_attributes(self):
        state = State()
        self.assertEqual(state.name, "")
        self.assertTrue(hasattr(state, "id"))


if __name__ == "__main__":
    unittest.main()
