#!/usr/bin/python3
"""Tests for FileStorage class."""
import unittest
import os
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel


class TestFileStorage(unittest.TestCase):
    def setUp(self):
        self.storage = FileStorage()

    def test_all_returns_dict(self):
        self.assertIsInstance(self.storage.all(), dict)

    def test_new(self):
        model = BaseModel()
        self.storage.new(model)
        key = "BaseModel.{}".format(model.id)
        self.assertIn(key, self.storage.all())

    def test_save_reload(self):
        model = BaseModel()
        model.save()
        self.assertTrue(os.path.exists("file.json"))


if __name__ == "__main__":
    unittest.main()
