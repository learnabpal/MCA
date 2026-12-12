from pathlib import Path




BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "django-insecure-upi-student-project-key-change-before-deployment"
DEBUG = True
ALLOWED_HOSTS = [ "127.0.0.1", "localhost", "testserver", "apparatus.arnabpal.in" ]

INSTALLED_APPS = [
	"django.contrib.staticfiles",
	"analyser",
]

MIDDLEWARE = [
	"django.middleware.security.SecurityMiddleware",
	"django.middleware.common.CommonMiddleware",
	"django.middleware.csrf.CsrfViewMiddleware",
	"django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "upilyser.urls"

TEMPLATES = [ {
	"BACKEND"  : "django.template.backends.django.DjangoTemplates",
	"DIRS"     : [ BASE_DIR / "templates" ],
	"APP_DIRS" : True,
	"OPTIONS"  : { "context_processors" : [ "django.template.context_processors.csrf" ] },
} ]

WSGI_APPLICATION = "upilyser.wsgi.application"
STATIC_URL = "static/"
STATICFILES_DIRS = [ BASE_DIR / "static" ]
STATIC_ROOT = BASE_DIR / "staticfiles"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
