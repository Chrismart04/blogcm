# ============================================================================
#  Archivo WSGI para PythonAnywhere
# ----------------------------------------------------------------------------
#  Copia TODO este contenido en el editor del archivo WSGI de tu web en
#  PythonAnywhere (pestaña "Web" -> enlace "WSGI configuration file"),
#  BORRANDO lo que venga por defecto.
#
#  Sustituye los 2 sitios que dicen  TU_USUARIO  por tu usuario real de
#  PythonAnywhere (el mismo que aparece en <usuario>.pythonanywhere.com).
# ============================================================================

import os
import sys

# --- Ruta del proyecto (donde está manage.py) ------------------------------
path = '/home/TU_USUARIO/blogcm'
if path not in sys.path:
    sys.path.insert(0, path)

# --- Variables de entorno de producción ------------------------------------
os.environ['DJANGO_SETTINGS_MODULE'] = 'blog_enterprise.settings'
os.environ['DJANGO_DEBUG'] = 'False'
os.environ['DJANGO_SECRET_KEY'] = 'PEGA_AQUI_TU_SECRET_KEY'   # <-- no la subas al repo
os.environ['DJANGO_ALLOWED_HOSTS'] = 'TU_USUARIO.pythonanywhere.com'

# --- Arranque de Django ------------------------------------------------------
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
