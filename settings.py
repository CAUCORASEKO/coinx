import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet
import dj_database_url

# BASE_DIR viittaa projektin juurihakemistoon
BASE_DIR = Path(__file__).resolve().parent.parent

# Projektin juurihakemisto
PROJECT_ROOT = BASE_DIR / "inversor-main"

# Yleiset asetukset
SECRET_KEY = os.getenv('SECRET_KEY', 'django-insecure-05zaqfi0rmq(+6xw70jpted)-6wy*$lnp&)&4k=(6-x-no)fa0')  # Salainen avain
DEBUG = os.getenv('DEBUG', 'True') == 'True'  # Debug-tila
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'coinx-227b6bad0b17.herokuapp.com,localhost,127.0.0.1').split(',')  # Sallitut isännät
CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']  # Luotetut CSRF-alkuperät

BASE_URL = "https://coinx-227b6bad0b17.herokuapp.com"

# Sovellukset
INSTALLED_APPS = [
    'django.contrib.admin',  # Admin-paneeli
    'django.contrib.auth',  # Autentikointi
    'django.contrib.contenttypes',  # Sisältötyypit
    'django.contrib.sessions',  # Istunnot
    'django.contrib.messages',  # Viestit
    'django.contrib.staticfiles',  # Staattiset tiedostot
    'web',  # Mukautettu sovellus
]

# Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # Suojaus
    'whitenoise.middleware.WhiteNoiseMiddleware',  # WhiteNoise staattisia tiedostoja varten
    'django.contrib.sessions.middleware.SessionMiddleware',  # Istuntomiddleware
    'django.middleware.common.CommonMiddleware',  # Yleinen middleware
    'django.middleware.csrf.CsrfViewMiddleware',  # CSRF-suojaus
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Autentikointimiddleware
    'django.contrib.messages.middleware.MessageMiddleware',  # Viestien käsittely
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Clickjacking-suojaus
]

# URL-konfiguraatio
ROOT_URLCONF = 'urls'

# Mallipohjat
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Käytettävä mallipohjajärjestelmä
        'DIRS': [BASE_DIR / 'web/templates'],  # Mallipohjien hakemistot
        'APP_DIRS': True,  # Sovellusten mallipohjien käyttö
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',  # Debug-tiedot
                'django.template.context_processors.request',  # Pyyntö-objekti
                'django.contrib.auth.context_processors.auth',  # Autentikointikonteksti
                'django.contrib.messages.context_processors.messages',  # Viestikonteksti
            ],
        },
    },
]

# WSGI-sovellus
WSGI_APPLICATION = 'wsgi.application'

# Tietokanta-asetukset
DATABASES = {
    'default': dj_database_url.config(default=os.getenv('DATABASE_URL', f'sqlite:///{BASE_DIR / "db.sqlite3"}'))
}

# Salasanan validointiasetukset
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},  # Käyttäjäkohtainen validointi
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},  # Vähimmäispituus
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},  # Yleiset salasanat
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},  # Numeeriset salasanat
]

# Kansainvälistyminen ja aikavyöhykkeet
LANGUAGE_CODE = 'en-us'  # Kieli
TIME_ZONE = 'UTC'  # Aikavyöhyke
USE_I18N = True  # Kansainvälistymisen käyttö
USE_TZ = True  # Aikavyöhykkeiden käyttö

# Staattisten tiedostojen asetukset
if DEBUG:
    # Kehitystilassa
    STATIC_URL = '/static/'  # Staattisten tiedostojen URL
    STATICFILES_DIRS = [BASE_DIR / 'web' / 'static']  # Kehityksen staattisten tiedostojen sijainti
    STATIC_ROOT = BASE_DIR / 'staticfiles'  # Tuotannon kerättyjen tiedostojen sijainti
else:
    # Tuotantotilassa
    STATIC_URL = '/static/'
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'  # WhiteNoise-optimoitu varastointi
    STATIC_ROOT = '/app/staticfiles'  # Heroku-spesifinen sijainti

# WhiteNoise staattisten tiedostojen palveluun tuotannossa
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # WhiteNoise optimoi staattiset tiedostot
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Debug-tiedot tulostettavaksi
print("BASE_DIR:", BASE_DIR)
print("PROJECT_ROOT:", PROJECT_ROOT)

# Oletuskenttä malliobjekteille
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Sähköpostiasetukset
if DEBUG:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'  # Tulostus konsoliin
else:
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'  # SMTP-käyttö
    EMAIL_HOST = 'smtp.gmail.com'  # Sähköpostipalvelin
    EMAIL_PORT = 587  # SMTP-portti
    EMAIL_USE_TLS = True  # TLS-salaus
    EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', 'projektiraseko@gmail.com')  # Sähköpostin käyttäjä
    EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', 'kzxh kpym soty quxe')  # Salasana
    DEFAULT_FROM_EMAIL = EMAIL_HOST_USER  # Lähettäjän sähköposti

# CoinPayments API -asetukset
import os

# CoinPayments API -asetukset
COINPAYMENTS_API_KEY = os.getenv('COINPAYMENTS_API_KEY')
COINPAYMENTS_API_SECRET = os.getenv('COINPAYMENTS_API_SECRET')

# Telegram-asetukset
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')


# Salausasetukset
ENCRYPTION_KEY = b'pkx0QTEggCmVkVwWoHXVzivoNw8AHd9KxLvYU1piCCQ='  # Salausavain
if not ENCRYPTION_KEY:
    print("VAROITUS: 'ENCRYPTION_KEY' ei ole määritetty ympäristömuuttujissa.", file=sys.stderr)
else:
    try:
        Fernet(ENCRYPTION_KEY)  # Tarkistetaan avaimen kelpoisuus
        print("ENCRYPTION_KEY ladattu ja kelvollinen.", file=sys.stderr)
    except Exception as e:
        print(f"VIRHE: Salausavain ei ole kelvollinen: {e}", file=sys.stderr)
        ENCRYPTION_KEY = None

# Sisäänkirjautumisen jälkeinen uudelleenohjaus
LOGIN_REDIRECT_URL = '/dashboard/'

# Tuotannon suojausasetukset
if not DEBUG:
    CSRF_TRUSTED_ORIGINS = ['https://coinx-227b6bad0b17.herokuapp.com']  # Luotetut CSRF-alkuperät
    SECURE_SSL_REDIRECT = True  # Ohjataan HTTPS:ään
    SESSION_COOKIE_SECURE = True  # Istuntoevästeet vain HTTPS:lle
    CSRF_COOKIE_SECURE = True  # CSRF-evästeet vain HTTPS:lle
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')  # Proxyn SSL-tiedot

# Lokiasetukset
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',  # Tulostus konsoliin
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',  # Pääjuuren debug-taso
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'DEBUG',  # Django-sovelluksen lokitus
            'propagate': True,
        },
        'web': {
            'handlers': ['console'],
            'level': 'DEBUG',  # Mukautetun sovelluksen lokitus
            'propagate': True,
        },
    },
}
