"""
WSGI config for bookmarkproject.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookmarkproject.settings')

application = get_wsgi_application()
