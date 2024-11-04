# Tämä tiedosto määrittää Djangon käyttämään WSGI-moduulia web.settings-asetuksissa (your_app.settings)

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'web.settings')
application = get_wsgi_application()

