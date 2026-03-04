"""
WSGI config for escuela project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/wsgi/
"""

# import os

# from django.core.wsgi import get_wsgi_application

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'escuela.settings')

# application = get_wsgi_application()
#--------------------------------------------------------
import sys
import os

path = '/home/tuusuario/tuproyecto'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'tuproyecto.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
#------------------------------------------------------
