#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals
import os.path

PROJECT_PATH = os.path.realpath(os.path.dirname(__file__))

AUTHOR = u'David Paule'
AUTHOR_URL = '{slug}.html'
AUTHOR_SAVE_AS = '{slug}.html'
TAG_URL = '{slug}.html'
TAG_SAVE_AS = '{slug}.html'
CATEGORY_URL = '{slug}.html'
CATEGORY_SAVE_AS = '{slug}.html'

PLUGIN_PATH = os.path.join(PROJECT_PATH, 'pelican-plugins')
PLUGINS = ['sitemap', 'gzip_cache']

SITEMAP = {
    'format': 'xml',
    'priorities': {
        'articles': 0.5,
        'indexes': 0.5,
        'pages': 0.5
    },
    'changefreqs': {
        'articles': 'monthly',
        'indexes': 'daily',
        'pages': 'monthly'
    }
}

SITENAME = u'David Paule'
SITEURL = 'http://davidpaule.es'
RELATIVE_URL = False
THEME = os.path.join(PROJECT_PATH, 'davidpaule-theme')
TIMEZONE = 'Europe/Paris'
EMAIL = 'jdavipaule@gmail.com'

DEFAULT_LANG = u'es'

# Pelican can handle disqus comments, specify the sitename you’ve filled in on
# disqus
DISQUS_SITENAME = "davidpaule"

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None

# Blogroll
LINKS =  (('Pelican', 'http://getpelican.com/'),
          ('Python.org', 'http://python.org/'),
          ('Jinja2', 'http://jinja.pocoo.org/'),
          ('You can modify those links in your config file', '#'),)

# Social widget
SOCIAL = (('twitter', 'http://twitter.com/salias'),
          ('github', 'http://github.com/Salias'),
          ('linkedin', 'http://es.linkedin.com/in/davidpaule'),)

DEFAULT_PAGINATION = 10


# A list of files to copy from the source to the destination
FILES_TO_COPY = (
				(os.path.join(PROJECT_PATH, 'extra/robots.txt'), 'robots.txt'),
                (os.path.join(PROJECT_PATH, 'extra/favicon.ico'), 'favicon.ico'),
                )


# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True
