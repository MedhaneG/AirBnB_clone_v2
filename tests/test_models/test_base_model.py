#!/usr/bin/python3
"""Tests for BaseModel class."""
import unittest
from models.base_model import BaseModel
from datetime import datetime


class TestBaseModel(unittest.TestCase):
    """Test BaseModel."""

    def test_init(self):
        model = BaseModel()
        self.assertIsInstance(model.id, str)
        self.assertIsInstance(model.created_at, datetime)
        self.assertIsInstance(model.updated_at, datetime)

    def test_str(self):
        model = BaseModel()
        self.assertIn("BaseModel", str(model))
        self.assertIn(model.id, str(model))

    def test_to_dict(self):
        model = BaseModel()
        d = model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)

    def test_kwargs(self):
        model = BaseModel()
        d = model.to_dict()
        new_model = BaseModel(**d)
        self.assertEqual(model.id, new_model.id)
        self.assertIsNot(model, new_model)

    def test_save(self):
        model = BaseModel()
        old = model.updated_at
        model.save()
        self.assertNotEqual(old, model.updated_at)


if __name__ == "__main__":
    unittest.main()


# to_dict test

# id unique test
