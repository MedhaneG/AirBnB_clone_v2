#!/usr/bin/python3
"""HBnB console - command interpreter for AirBnB clone."""
import cmd
import shlex
from models import storage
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


class HBNBCommand(cmd.Cmd):
    """HBNB command interpreter."""
    prompt = "(hbnb) "

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """EOF to exit the program."""
        print()
        return True

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_create(self, arg):
        """Create a new instance: create <class> [param1=value1 ...]"""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        if args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        new_instance = classes[args[0]]()
        # Handle key=value params
        for param in args[1:]:
            if "=" in param:
                key, value = param.split("=", 1)
                # Parse value
                if value.startswith('"') and value.endswith('"'):
                    value = value[1:-1].replace("_", " ").replace('\\"', '"')
                elif "." in value:
                    try:
                        value = float(value)
                    except ValueError:
                        continue
                else:
                    try:
                        value = int(value)
                    except ValueError:
                        continue
                setattr(new_instance, key, value)
        new_instance.save()
        print(new_instance.id)

    def do_show(self, arg):
        """Show an instance: show <class> <id>"""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        if args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
        else:
            print(obj)

    def do_destroy(self, arg):
        """Destroy an instance: destroy <class> <id>"""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        if args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
        else:
            del storage.all()[key]
            storage.save()

    def do_all(self, arg):
        """Show all instances or all of a class: all [class]"""
        args = shlex.split(arg)
        if args and args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        if args:
            objs = storage.all(classes[args[0]])
        else:
            objs = storage.all()
        print([str(v) for v in objs.values()])

    def do_count(self, arg):
        """Count instances of a class: count <class>"""
        args = shlex.split(arg)
        if not args or args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        count = len(storage.all(classes[args[0]]))
        print(count)

    def do_update(self, arg):
        """Update an instance: update <class> <id> <attr> <value>"""
        args = shlex.split(arg)
        if not args:
            print("** class name missing **")
            return
        if args[0] not in classes:
            print("** class doesn\'t exist **")
            return
        if len(args) < 2:
            print("** instance id missing **")
            return
        key = "{}.{}".format(args[0], args[1])
        obj = storage.all().get(key)
        if obj is None:
            print("** no instance found **")
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        attr = args[2]
        value = args[3]
        # Type casting
        try:
            if "." in value:
                value = float(value)
            else:
                value = int(value)
        except ValueError:
            pass
        setattr(obj, attr, value)
        obj.save()

    def default(self, line):
        """Handle <class>.<command>() syntax."""
        if "." not in line:
            print("*** Unknown syntax: {}".format(line))
            return
        cls_name, rest = line.split(".", 1)
        if cls_name not in classes:
            print("** class doesn\'t exist **")
            return
        if rest == "all()":
            self.do_all(cls_name)
        elif rest == "count()":
            self.do_count(cls_name)
        elif rest.startswith("show(") and rest.endswith(")"):
            id_str = rest[5:-1].strip('"').strip("'")
            self.do_show("{} {}".format(cls_name, id_str))
        elif rest.startswith("destroy(") and rest.endswith(")"):
            id_str = rest[8:-1].strip('"').strip("'")
            self.do_destroy("{} {}".format(cls_name, id_str))
        elif rest.startswith("update(") and rest.endswith(")"):
            content = rest[7:-1]
            # Handle dictionary update
            if "{" in content:
                parts = content.split(",", 1)
                id_str = parts[0].strip().strip('"').strip("'")
                dict_str = parts[1].strip()
                try:
                    d = eval(dict_str)
                    for k, v in d.items():
                        self.do_update('{} {} {} "{}"'.format(cls_name, id_str, k, v))
                except Exception:
                    pass
            else:
                parts = content.split(",")
                if len(parts) >= 3:
                    id_str = parts[0].strip().strip('"').strip("'")
                    attr = parts[1].strip().strip('"').strip("'")
                    val = parts[2].strip().strip('"').strip("'")
                    self.do_update('{} {} {} "{}"'.format(cls_name, id_str, attr, val))
        else:
            print("*** Unknown syntax: {}".format(line))


if __name__ == "__main__":
    HBNBCommand().cmdloop()


# fix parsing

# error handling

# type casting

# count fix

# save after destroy

# syntax fix

# validate class
