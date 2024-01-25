#!/usr/bin/python3
"""Fabric script to delete out-of-date archives."""
from fabric.api import local, run, env
import os

env.hosts = ["100.25.46.130", "54.89.109.130"]
env.user = "ubuntu"


def do_clean(number=0):
    """Delete out-of-date archives.
    
    Args:
        number: number of archives to keep (0 or 1 keeps only most recent)
    """
    number = int(number)
    if number < 2:
        number = 1

    # Clean local versions
    archives = sorted(os.listdir("versions"))
    for archive in archives[:-number]:
        local("rm versions/{}".format(archive))

    # Clean remote
    run("ls -t /data/web_static/releases/ | tail -n +{} | "
        "xargs -I {{}} rm -rf /data/web_static/releases/{{}}".format(
            number + 1))

