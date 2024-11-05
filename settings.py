import os
import sys
import logging
from pathlib import Path
from cryptography.fernet import Fernet
import dj_database_url

# Projektin polun asetus: BASE_DIR / 'alihakemisto'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Salainen avain ja debug-asetukset
# SECRET_KEY luodaan ja haetaan ympäristömuuttujista, varmistaen, että se on turvallinen tuotantokäytössä.
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-05zaqfi0rmq(+6xw70jpted)-6wy*$lnp&)&4k=(6-x-no)fa0')
DEBUG = os.getenv('DEBUG', 'True') == 'True'

# Sallitut isännät
# ALLOWED_HOSTS määrittää sallitut isännät. Herokussa käytetään Heroku-sovelluksen URL-osoitetta.
ALLOWED_HOSTS = ['coinx-227b6bad0b17.herokuapp.com', 'localhost', '127.0.0.1']

# CSRF-trusted origins
# Määritellään CSRF-trusted origins, jotta vältytään ongelmilta tuotannossa.
CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']

# BASE_URL määrittää sovelluksen perus-URL-osoitteen, joka käytetään linkkien generoinnissa
BASE_URL = "https://coinx-227b6bad0b17.herokuapp.com"

# Sovellusmääritykset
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

# ROOT_URLCONF määrittää URL-konfiguraation
ROOT_URLCONF = 'urls'

# Templaatit, jotka määrittävät, mistä Django hakee sivupohjia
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

# WSGI-määritys
WSGI_APPLICATION = 'wsgi.application'

# Tietokannan konfigurointi
# PostgreSQL käytössä tuotannossa, SQLite kehityksessä.
DATABASES = {
    'default': dj_database_url.config(default=os.getenv('DATABASE_URL', f'sqlite:///{BASE_DIR / "db.sqlite3"}'))
}

# Salasanan validointiasetukset tuotantokäyttöä varten
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Kansainvälistymisasetukset
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Staattiset tiedostot (CSS, JavaScript, kuvat)
# URL staattisille tiedostoille
# STATIC_URL määrittää, millä URL-osoitteella staattiset tiedostot ovat saatavilla sovelluksessa.
STATIC_URL = '/static/'

# Staattisten tiedostojen tallennussijainti tuotantoympäristössä
# STATIC_ROOT kertoo, mihin kansioon collectstatic-komento tallentaa kaikki staattiset tiedostot tuotantoa varten.
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Staattisten tiedostojen säilytys Whitenoisen avulla
# STATICFILES_STORAGE asettaa Whitenoisen käyttöön tuotantoympäristössä staattisten tiedostojen käsittelemiseksi tehokkaasti.
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Kehitysympäristön staattisten tiedostojen lisäkansiot
# STATICFILES_DIRS sisältää ne kansiot, joissa staattiset tiedostot sijaitsevat kehitysympäristössä.
# Tässä tapauksessa se osoittaa web/static/web-kansioon, jossa CSS, kuvat ja muut tiedostot sijaitsevat.
STATICFILES_DIRS = [BASE_DIR / 'web' / 'static' / 'web']

# Ensisijainen avainkentän tyyppi
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Sähköpostin konfigurointi Gmailia varten
if DEBUG:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
    EMAIL_HOST = 'smtp.gmail.com'
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True
    EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', 'projektiraseko@gmail.com')  # Aseta ympäristömuuttujana Herokussa
    EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', 'kzxh kpym soty quxe')  # Aseta ympäristömuuttujana Herokussa
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER


# CoinPayments API-avaimet
COINPAYMENTS_API_KEY = os.getenv('COINPAYMENTS_API_KEY')
COINPAYMENTS_API_SECRET = os.getenv('COINPAYMENTS_API_SECRET')

# ENCRYPTION_KEY pakotettu asetuksissa testausta varten
# Varmista, että käytät turvallista avainta tuotantokäytössä.
ENCRYPTION_KEY = b'pkx0QTEggCmVkVwWoHXVzivoNw8AHd9KxLvYU1piCCQ='
if not ENCRYPTION_KEY:
    print("WARNING: 'ENCRYPTION_KEY' is not set in the environment variables.", file=sys.stderr)
else:
    print(f"ENCRYPTION_KEY (forced in settings.py file): {ENCRYPTION_KEY}", file=sys.stderr)
    try:
        Fernet(ENCRYPTION_KEY)
        print("ENCRYPTION_KEY loaded correctly and is valid.", file=sys.stderr)
    except Exception as e:
        print(f"ERROR: Invalid encryption key: {e}", file=sys.stderr)
        ENCRYPTION_KEY = None

# Kirjautumisen uudelleenohjaus-URL
LOGIN_REDIRECT_URL = '/dashboard/'

# Turvallisuusasetukset tuotannolle
if not DEBUG:
    CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Lokiasetukset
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
