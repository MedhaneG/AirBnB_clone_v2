#!/usr/bin/python3
"""Fabric script that creates and distributes an archive."""
from fabric.api import env
from os.path import exists

env.hosts = ["100.25.46.130", "54.89.109.130"]
env.user = "ubuntu"


def deploy():
    """Create archive and deploy to servers."""
    from importlib import import_module
    pack = import_module("1-pack_web_static")
    deploy_fn = import_module("2-do_deploy_web_static")

    archive_path = pack.do_pack()
    if archive_path is None:
        return False
    return deploy_fn.do_deploy(archive_path)

