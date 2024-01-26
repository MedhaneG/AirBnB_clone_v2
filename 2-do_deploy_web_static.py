#!/usr/bin/python3
"""Fabric script to distribute an archive to web servers."""
from fabric.api import put, run, env
import os

env.hosts = ["100.25.46.130", "54.89.109.130"]
env.user = "ubuntu"


def do_deploy(archive_path):
    """Distribute an archive to web servers."""
    if not os.path.exists(archive_path):
        return False
    try:
        filename = archive_path.split("/")[-1]
        name = filename.split(".")[0]
        put(archive_path, "/tmp/{}".format(filename))
        run("mkdir -p /data/web_static/releases/{}/".format(name))
        run("tar -xzf /tmp/{} -C /data/web_static/releases/{}/".format(
            filename, name))
        run("rm /tmp/{}".format(filename))
        run("mv /data/web_static/releases/{}/web_static/* "
            "/data/web_static/releases/{}/".format(name, name))
        run("rm -rf /data/web_static/releases/{}/web_static".format(name))
        run("rm -rf /data/web_static/current")
        run("ln -s /data/web_static/releases/{}/ "
            "/data/web_static/current".format(name))
        print("New version deployed!")
        return True
    except Exception:
        return False


# path fix
