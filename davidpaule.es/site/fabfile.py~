#!/usr/bin/env python
# -*- coding: utf8 -*-

"""
    fabfile.py: A fabric script for generate my personal blog
"""

__author__ = "Jorge David González Paule <jdavidpaule@gmail.com>"
__license__ = "GNU General Public License version 3"
__date__ = "07/04/2013"
__version__ = "0.1"

import os
from fabric.api import *
from fabric.contrib.project import rsync_project
from fabric.contrib.console import confirm

PELICAN_REPOSITORY = "git://github.com/ametaireau/pelican.git"
PROD = "web370.webfaction.com"
REMOTE_USER = "sergio1986"
PROD_PATH = "/home/sergio1986/webapps/davidpaule"
ROOT_PATH = os.path.abspath(os.path.dirname(__file__))
ENV_PATH = os.path.join(ROOT_PATH, "env")
PELICAN = os.path.join(ROOT_PATH, "pelican")
CONFIG_FILE = os.path.join(ROOT_PATH, "pelicanconf.py")
OUTPUT = os.path.join(ROOT_PATH, "output")
CONTENT = os.path.join(ROOT_PATH, "content")


def _browse():
    """Browse the local Devserver site."""
    local("chromium-browser http://127.0.0.1:8000/ > /dev/null 2>&1")

def _devserver():
    """Inicializar el servidor local de desarrollo en http://127.0.0.1:8000/."""
    local("make devserver > /dev/null 2>&1".format(OUTPUT))

def _gen(autoreload=False):
    """Generate the site from source."""
    local("make html 2>/dev/null &")
    local("git add {0} &".format(OUTPUT))

def _clean():
    "Remove the output folder."
    local("rm -rf {0}/* 2>/dev/null &".format(OUTPUT))

def regen():
    """Regenerate the site from source."""
    _clean()
    _gen()

def commit(texto):
    """Commit y Push al repositorio en Bitbucket."""
    local("rm " + ROOT_PATH + "/*.pyc")
    local("git add " + ROOT_PATH)
    local("git commit -m " + '"'+texto+'"')
    local("git push -u origin --all")

@hosts(REMOTE_USER + "@" + PROD)
def publish():
    """Publish into remote web server with rsync."""
    #regen()
    #_devserver()
    #_browse()
    if confirm("¿Estas seguro de querer publicarlo?"):
        rsync_project(PROD_PATH, OUTPUT + "/", delete=True)

def new_blog(title):
    title = title.replace(" ", "_")
    """Crea un nuevo articulo en blog. Luego lo añade al repositorio"""
    local("sublime_text {0}/content/blog/{1}.rst 2>/dev/null &".
          format(ROOT_PATH, title))
    _devserver()
    _browse()
    _gen(True)


def img4web(delete=True, source=""):
    """Optimize .jpg & .png images and copy them into source pictures dir."""
    local("./img4web.py -d {0} {1} {2}".
          format(os.path.join(ROOT_PATH, CONTENT + "/images"),
                 "--delete" if delete else "",
                 "-s {0}".format(source) if source else ""))
