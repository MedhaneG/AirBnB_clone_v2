#!/usr/bin/python3
"""Fabric script to generate .tgz archive from web_static folder."""
from fabric.api import local
from datetime import datetime
import os


def do_pack():
    """Create a .tgz archive from the web_static folder."""
    try:
        if not os.path.exists("versions"):
            os.makedirs("versions")
        now = datetime.now()
        filename = "versions/web_static_{}.tgz".format(
            now.strftime("%Y%m%d%H%M%S")
        )
        local("tar -cvzf {} web_static".format(filename))
        return filename
    except Exception:
        return None

