from .common import *


DEBUG = True
# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-^!cfy(kd96jgt=mi95rm3n*9%q=qhm=)t!8%+w!zhd(5p*#wo*'

ALLOWED_HOSTS = []

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'storefront3', #database name ar models gula hocche table name field gula column name 
        'USER': 'root',
        'PASSWORD': '1234',   # empty string
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
