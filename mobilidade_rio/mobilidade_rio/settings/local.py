from os import getenv
from .base import *
from .database import postgres_options

# Django settings

ALLOWED_HOSTS = ["*"]

DATABASES = {
    'default': {
        "ENGINE": getenv("DB_ENGINE", "django.db.backends.postgresql"),
        "NAME": getenv("DB_NAME", "postgres"),
        "USER": getenv("DB_USER", "postgres"),
        "PASSWORD": getenv("DB_PASSWORD"),
        "HOST": getenv("DB_HOST", "localhost"),
        "PORT": getenv("DB_PORT", "5434"),
        "OPTIONS": postgres_options(default_sslmode="prefer"),
    }
}
