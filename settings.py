import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet
import dj_database_url

# BASE_DIR osoittaa projektin juureen.
BASE_DIR = Path(__file__).resolve().parent.parent

# Yleiset asetukset
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-05zaqfi0rmq(+6xw70jpted)-6wy*$lnp&)&4k=(6-x-no)fa0')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = ['coinx-227b6bad0b17.herokuapp.com', 'localhost', '127.0.0.1']
CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']
BASE_URL = "https://coinx-227b6bad0b17.herokuapp.com"

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'web',  # Mukautettu sovellus
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'web/templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'wsgi.application'

# Tietokanta-asetukset
DATABASES = {
    'default': dj_database_url.config(default=os.getenv('DATABASE_URL', f'sqlite:///{BASE_DIR / "db.sqlite3"}'))
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Asegúrate de que BASE_DIR esté correctamente configurado para incluir la carpeta del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BASE_DIR / "inversor-main"  # Actualiza esto para reflejar la ruta completa

# URL de archivos estáticos
STATIC_URL = '/static/'

# Carpeta en la que se almacenan los archivos estáticos para producción
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Uso de Whitenoise para servir archivos estáticos en producción
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Directorio de archivos estáticos para desarrollo (ajusta la ruta según sea necesario)
STATICFILES_DIRS = [PROJECT_ROOT / 'web' / 'static']

print("BASE_DIR:", BASE_DIR)
print("PROJECT_ROOT:", PROJECT_ROOT)







DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Sähköpostin asetukset Gmailille
if DEBUG:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True
    EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', 'projektiraseko@gmail.com')
    EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', 'kzxh kpym soty quxe')
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER

# CoinPayments API-asetukset
COINPAYMENTS_API_KEY = os.getenv('COINPAYMENTS_API_KEY')
COINPAYMENTS_API_SECRET = os.getenv('COINPAYMENTS_API_SECRET')

# Salausavain-asetukset
ENCRYPTION_KEY = b'pkx0QTEggCmVkVwWoHXVzivoNw8AHd9KxLvYU1piCCQ='
if not ENCRYPTION_KEY:
    print("WARNING: 'ENCRYPTION_KEY' ei ole asetettu ympäristömuuttujissa.", file=sys.stderr)
else:
    try:
        Fernet(ENCRYPTION_KEY)
        print("ENCRYPTION_KEY ladattu oikein ja on kelvollinen.", file=sys.stderr)
    except Exception as e:
        print(f"ERROR: Salausavain ei kelpaa: {e}", file=sys.stderr)
        ENCRYPTION_KEY = None

LOGIN_REDIRECT_URL = '/dashboard/'

# Turvallisuusasetukset tuotantoon
if not DEBUG:
    CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'DEBUG',
            'propagate': True,
        },
        'web': {
            'handlers': ['console'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
