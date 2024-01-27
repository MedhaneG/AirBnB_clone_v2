#!/usr/bin/python3
"""FileStorage module - serializes/deserializes instances to/from JSON."""
import json
import os


class FileStorage:
    """Serializes instances to a JSON file and deserializes JSON file to instances."""

    __file_path = "file.json"
    __objects = {}

    def all(self, cls=None):
        """Return all objects or objects of a specific class."""
        if cls is None:
            return FileStorage.__objects
        return {k: v for k, v in FileStorage.__objects.items()
                if type(v).__name__ == cls.__name__}

    def new(self, obj):
        """Add obj to __objects."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to the JSON file."""
        d = {}
        for key, obj in FileStorage.__objects.items():
            d[key] = obj.to_dict()
        with open(FileStorage.__file_path, "w") as f:
            json.dump(d, f)

    def reload(self):
        """Deserialize the JSON file to __objects."""
        from models.base_model import BaseModel
        from models.user import User
        from models.state import State
        from models.city import City
        from models.amenity import Amenity
        from models.place import Place
        from models.review import Review

        classes = {
            "BaseModel": BaseModel, "User": User, "State": State,
            "City": City, "Amenity": Amenity, "Place": Place, "Review": Review
        }
        if not os.path.isfile(FileStorage.__file_path):
            return
        with open(FileStorage.__file_path, "r") as f:
            data = json.load(f)
        for key, val in data.items():
            cls_name = val.get("__class__")
            if cls_name in classes:
                FileStorage.__objects[key] = classes[cls_name](**val)

    def delete(self, obj=None):
        """Delete obj from __objects if it exists."""
        if obj is None:
            return
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects.pop(key, None)

    def close(self):
        """Call reload() for deserialization."""
        self.reload()


# filter fix

# close

# import order
