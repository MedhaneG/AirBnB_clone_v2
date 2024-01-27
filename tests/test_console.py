#!/usr/bin/python3
"""Tests for the HBnB console."""
import unittest
from io import StringIO
from unittest.mock import patch
from console import HBNBCommand


class TestConsole(unittest.TestCase):
    def test_quit(self):
        with patch("sys.stdout", new=StringIO()):
            self.assertTrue(HBNBCommand().onecmd("quit"))

    def test_create_missing_class(self):
        with patch("sys.stdout", new=StringIO()) as output:
            HBNBCommand().onecmd("create")
            self.assertEqual(output.getvalue().strip(), "** class name missing **")

    def test_create_invalid_class(self):
        with patch("sys.stdout", new=StringIO()) as output:
            HBNBCommand().onecmd("create InvalidClass")
            self.assertEqual(output.getvalue().strip(), "** class doesn\'t exist **")

    def test_show_missing_id(self):
        with patch("sys.stdout", new=StringIO()) as output:
            HBNBCommand().onecmd("show BaseModel")
            self.assertEqual(output.getvalue().strip(), "** instance id missing **")

    def test_empty_line(self):
        with patch("sys.stdout", new=StringIO()) as output:
            HBNBCommand().onecmd("")
            self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()


# specific asserts
