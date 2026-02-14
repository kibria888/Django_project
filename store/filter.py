from django_filters.rest_framework import FilterSet
from .models import Product
class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields ={
            'collection_id':['exact'],
            'unit_price' : ['lt','gt'] 

        }
#filterset_fields ache abar filterset_class ache 
#filterset_fields er jonno alada kore emon file and CLASS DEFINE KORTE HOY NA ..
#but amra filter er jonno ei advanced process tai use korbo  
        
