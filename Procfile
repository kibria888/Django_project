release : python manage.py migrate
web:gunicorn storferont.wsgi
worker:celery -A storferont worker
