import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE' , 'storferont.settings.dev')
#mane default ki settings programme e ache 

celery = Celery('storferont') #celery object banalam je asole kaaj korbe 

celery.config_from_object('django.conf:settings' ,namespace='CELERY')
#default ki ki settings er upore  celery kaaj korbe ,
# oi settings gula conf er settings e ache and suru hobe Celery nam diye 


celery.autodiscover_tasks() # celery delay dekhe dnijei task khuje ber korbe 

