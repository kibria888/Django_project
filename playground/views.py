from django.shortcuts import render
from django.contrib.contenttypes.models import ContentType
from django.http import HttpResponse
from django.db.models import Q ,F ,Value ,DecimalField, ExpressionWrapper
from django.db.models.functions import Coalesce 
from django.db.models.aggregates import Count ,Max ,Min,Avg,Sum
from store.models import Product,Collection,Customer,Order,OrderItem,CartItem
from tags.models import TagItem,Tag
from django.utils.decorators import method_decorator
from django.core.cache import cache
from django.core.mail import send_mail ,mail_admins ,BadHeaderError,EmailMessage
from templated_mail.mail import BaseEmailMessage
from .tasks import notify_customers 
import requests

from django.views.decorators.cache import cache_page
from rest_framework.views import APIView

from rest_framework.views import APIView

import logging
logger = logging.getLogger(__name__) #playground.views
# Create your views here.
#a request handler
 
# def say_hello(request):

    # try:
    #     #send_mail('subject' , 'message' , 'kibria@gmail.com' ,['atif@gmail.com'] ) 
    #     #mail_admins('subject','message',html_message='How are you?')
    #     # message  = EmailMessage('subject' , 'message','from@kibria.com' , ['atif@gmail.com','alvan@gmail.com'])
    #     # message.attach_file('media/store/images/image.jpeg') this path is relative to main folder for this project it is related to django project
    #     # message.send()

    #     message = BaseEmailMessage( 
    #         template_name = 'emails/hello2.html' ,
    #         context  = {'name' : 'Kibria'} 
    #         ) Base mail is the child of of emailMassage class 

    #     message.send(['afif@kibria.com'])

    # except BadHeaderError:
    #     pass


    #notify_customers.delay('Hello') # ei function ta mainly task e define kora but eita delay deya tai 
    #eta ke view nije korbe na rather active redis ke dibe and redis oita worker chalu thakle taake dibe 
    
class Hello(APIView):
   # @method_decorator(cache_page(2*60))
    def get(self ,request):

        # content_type = ContentType.objects.get_for_model(Product)
        # queryset=TagItem.objects.select_related('tag').filter(
        #     content_type = content_type,
        #     object_id = 1)
        try:
            logger.info('Calling httpbin')
            response = requests.get('http://httpbin.org/delay/2')
            data = response.json()
            logger.info('Recieve the info')
        except requests.ConnectionError:
            logger.critical('Httpbin is off')

        return render(request, 'hello.html', {'result':data})

    


    #if we want to make manual caching    
    # key = 'httpbin_result'
    # if cache.get(key) is None:
    #     response = requests.get('http://httpbin.org/delay/5')
    #     data = response.json()
    #     cache.set(key ,data)
    #     # cache.set(key ,data,10*60) jodi time out change korte chai