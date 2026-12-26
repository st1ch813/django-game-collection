from pathlib import Path
from secrets import token_urlsafe

BASE_DIR = Path(__file__).resolve().parent
SECRET_KEY = token_urlsafe(50)

INSTALLED_APPS = ["games"]
ROOT_URLCONF = "collection.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
