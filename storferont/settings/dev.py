from .common import *


DEBUG = True
# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-^!cfy(kd96jgt=mi95rm3n*9%q=qhm=)t!8%+w!zhd(5p*#wo*'

ALLOWED_HOSTS = []

# Check if we are running inside Docker
IS_DOCKER = os.environ.get('DOCKER_RUNNING') == 'True'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'storefront',
        'USER': 'root',
        'PASSWORD': 'password',
        'HOST': 'db' if IS_DOCKER else '127.0.0.1', # Switch based on environment
        'PORT': '3306',
    }
}

# Do the same for Redis/Celery
CELERY_BROKER_URL = 'redis://redis:6379/1' if IS_DOCKER else 'redis://127.0.0.1:6379/1'