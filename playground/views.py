from django.shortcuts import render
from django.contrib.contenttypes.models import ContentType
from django.http import HttpResponse
from django.db.models import Q ,F ,Value ,DecimalField, ExpressionWrapper
from django.db.models.functions import Coalesce 
from django.db.models.aggregates import Count ,Max ,Min,Avg,Sum
from store.models import Product,Collection,Customer,Order,OrderItem,CartItem
from tags.models import TagItem,Tag
# Create your views here.
#a request handler
 
def say_hello(request):
    content_type = ContentType.objects.get_for_model(Product)
    queryset=TagItem.objects.select_related('tag').filter(
        content_type = content_type,
        object_id = 1)
    

    return render(request, 'hello.html', {'result': queryset})

    
