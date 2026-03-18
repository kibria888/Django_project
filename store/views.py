from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend 
from rest_framework.filters import SearchFilter,OrderingFilter
from rest_framework import status  ,generics ,permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet,GenericViewSet
from rest_framework.mixins import CreateModelMixin ,DestroyModelMixin ,RetrieveModelMixin
from rest_framework.pagination import PageNumberPagination
from .models import Product ,Collection ,OrderItem,Review,Cart,CartItem,Customer,Order ,ProductImage
from .serializers import ProductSerializer,ProductImageSerializer ,CollectionSerializer,ReviewSerializer,CartSerializer,CartItemSerializer,AddCartItemSerializer ,UpdateCartItemSerializer,CustomerSerializer,OrderSerializer,UpdateOrderSerializer,CreateOrderSerializer
from django.db.models.aggregates import Count ,Max ,Min,Avg,Sum #  ***this method are only applicable in views.py file please remember it ***
# Create your views here.
from .filter import ProductFilter
from .pagination import ProductPagination

from .permissions import AdminDelorUser,AdminOrUserRead,AdminOrReadOnly,FullDjangoMOdelPermissions

class ProductViewSet(ModelViewSet):
    queryset= Product.objects.prefetch_related('images').all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_class = ProductFilter 
    permission_classes = [AdminOrReadOnly]
    #importent things to notice ..amra ekhane notun file khule class define koray amader filterset_class define kora hoyeche otherwise filterset_fields define kora lagto
    search_fields = ['title','description','collection__id']
    ordering_fields = ['unit_price','last_update']
    pagination_class = ProductPagination
    # jekono ektay word thaklei result dibe 
    #pagination e always class define korte hoy ..fields define er option nai  
     
  

    def get_serializer_context(self):
        return  {'request':self.request}
    
    def destroy(self, request, *args, **kwargs):
        if OrderItem.objects.filter(product_id = kwargs['pk']).count() > 0:
            return  Response({"error":"this isnt be deleted"},status=status.HTTP_405_METHOD_NOT_ALLOWED)
        
        return super().destroy(request, *args, **kwargs)
    
# # ১. সব প্রোডাক্টের লিস্ট ক্যাশ করার জন্য
#     @method_decorator(cache_page(3 * 60))
#     def list(self, request, *args, **kwargs):
#         return super().list(request, *args, **kwargs)

#     # ২. একটি নির্দিষ্ট প্রোডাক্টের ডিটেইলস ক্যাশ করার জন্য
#     @method_decorator(cache_page(3 * 60))
#     def retrieve(self, request, *args, **kwargs):
#         return super().retrieve(request, *args, **kwargs)

    # def get_permissions(self):
    #     if self.request.method  == 'GET':
    #         return [permissions.AllowAny()]
    #     return [permissions.IsAuthenticated()]

   
    # def delete(self,request,pk):
    #     product = get_object_or_404(Product,pk = pk )
    #     if product.order_item_set.count() > 0:
    #        return Response({"error":"this isnt be deleted"},status=status.HTTP_405_METHOD_NOT_ALLOWED)
    #     product.delete()
    #     return Response(status=status.HTTP_204_NO_CONTENT) 




   
    
 #def get_queryset(self):
    #def get-serializer_class(self); jodi amra user wise different serializer use korte chai tahole use korbo
    #ei 2 method e amade slef use korte dey which is very importent 

 #this decorators has made the normal request to rst_framework request
#which we gonna response with rest_framework response
# @api_view(['GET' , 'POST'])
# def product_list(request) :
#     if request.method == 'GET':
#         productlist = Product.objects.select_related('collection').all() #here we add selectt_related to make less query ..more info in serializers.py 
#         serializer = ProductSerializer(productlist  , many = True ) #if we use link we  have to use context = {"request" : request}
 
#         return Response(serializer.data)
    
#     elif request.method == 'POST': #post use korle instance deya lage na  ..coz ager data to ami modify korbo na ..notun data add korbo 
#         serializer = ProductSerializer(data =request.data)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(serializer.data)
   
#lookup_field = 'id'


# def get(self,request,id):
#     product = get_object_or_404(Product, pk=id )
#     serializer = ProductSerializer(product)
#     return Response(serializer.data)
# def put(slef,request,id):
#     product = get_object_or_404(Product, pk=id )
#     serializer = ProductSerializer(product,data=request.data)
#     if serializer.is_valid(raise_exception=True):
#         serializer.save()
#         return Response(serializer.data ,status = status.HTTP_200_OK)
   






         


# @api_view(['GET' ,'POST' ])
# def collection_detail(request):
#     queryset = Collection.objects.annotate(product_count =Count('product') ).all()
#     if request.method == 'GET':
#         serializer = CollectionSerializer(queryset , many =True)
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer = CollectionSerializer(data = request.data )
#         if serializer.is_valid(raise_exception = True):
#             serializer.save()
#             return Response({"success":'successfully added new collection'} ,status = status.HTTP_201_CREATED)
        

# class CollectionList(generics.ListCreateAPIView):
#     queryset = Collection.objects.annotate(product_count = Count('products') )
#     serializer_class = CollectionSerializer 
     


# class CollectionDetail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Collection.objects.annotate(product_count =Count('products')).all()  #it seems very off but here we need to use the queryset 
#     serializer_class = CollectionSerializer

#     def delete(self,request,pk):
#         collection = get_object_or_404(Collection,pk=pk) 
#         if collection.products.count() >0:
#             return Response({"error":"this isnt be deleted"},status=status.HTTP_405_METHOD_NOT_ALLOWED)
#         collection.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

class ProductImageViewSet(ModelViewSet):
    serializer_class = ProductImageSerializer

    def get_serializer_context(self):
        return {'product_id' :self.kwargs['product_pk']}

    def get_queryset(self):
        return  ProductImage.objects.filter(product_id = self.kwargs['product_pk'])

class CollectionViewset(ModelViewSet):
    queryset =Collection.objects.annotate(product_count = Count('products')).all()
    serializer_class = CollectionSerializer
    permission_classes = [AdminOrReadOnly]


    def destroy(self, request, *args, **kwargs):
        collection = self.get_object()
        if collection.products.count() > 0:
            return Response({"error": "Cannot delete collection with products"}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

        return super().destroy(request, *args, **kwargs)

    # def delete(self,request,pk):

    #     collection = get_object_or_404(Collection,pk=pk) 
    #     if collection.products.count() >0:
    #         return Response({"error":"this isnt be deleted"},status=status.HTTP_405_METHOD_NOT_ALLOWED)
    #     collection.delete()
    #     return Response(status=status.HTTP_204_NO_CONTENT)

class ReviewViewSet(ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [AdminDelorUser]
    def get_queryset(self):
        product_id =self.kwargs['product_pk']
        return Review.objects.filter(product_id = product_id)
    
    def get_serializer_context(self):

        return {'product_id': self.kwargs['product_pk']} 
    #eikhane amra context serializer ke dilam dictionary akare serializer eita access korte parbe 
    

   

class CartviewSet(GenericViewSet,CreateModelMixin,DestroyModelMixin,RetrieveModelMixin):
    queryset = Cart.objects.prefetch_related('items__product').all()
    serializer_class = CartSerializer

  
        


class CartItemViewSet(ModelViewSet): 
    http_method_names = ['get','delete','patch','post']
    def get_serializer_class(self, *args, **kwargs):
        if self.request.method =='POST':
            return AddCartItemSerializer
        
    
        elif self.request.method =='PATCH':
            return UpdateCartItemSerializer
        
        return CartItemSerializer
    def get_serializer_context(self):
        return {'cart_id':self.kwargs['cart_pk']}
    
    def get_queryset(self):    
        queryset = CartItem.objects.all()
        cart_id = self.kwargs['cart_pk']
        return queryset.filter(cart_id = cart_id)
    

class CustomerViewSet(ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [FullDjangoMOdelPermissions]

    @action(detail=True,permission_classes =[permissions.DjangoModelPermissions] )
    def view_history(self,request,pk):
        return Response('Ok')

    @action(detail = False ,methods = ['GET','PUT'],permission_classes = [permissions.IsAuthenticated]) #actions ar method er parthokko bujte hobe re
    def me(self,request):
        customer= Customer.objects.get(user_id= request.user.id )
        if request.method == 'GET':
            
            serializer = CustomerSerializer(customer)
            return Response(serializer.data)
        elif request.method == 'PUT':
            serializer = CustomerSerializer(customer , data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)
        

class OrderViewSet(ModelViewSet):
    http_method_names = ['get','post','delete','patch','head','options']

    serializer_class = OrderSerializer
    permission_classes =[permissions.IsAuthenticated]

    def get_permissions(self):
        if self.request.method in ['PATCH','DELETE']:
            return [permissions.IsAdminUser()]
        return [permissions.IsAuthenticated()]
    

    def create(self, request, *args, **kwargs):
        serializer = CreateOrderSerializer(data = request.data,context ={'user_id':self.request.user.id} ) #type:ignore
        serializer.is_valid(raise_exception=True)
        order  =serializer.save()
        serializer = OrderSerializer(order)
        return Response(serializer.data)


    def get_serializer_class(self):
        
        if self.request.method == 'POST':
            return CreateOrderSerializer 
        elif self.request.method == 'PATCH':
            return UpdateOrderSerializer
        return OrderSerializer



    def get_queryset(self):

        if self.request.user.is_staff:
            return Order.objects.all()
        id = Customer.objects.only('id').get(user_id = self.request.user.id) # type: ignore
        return Order.objects.filter(customer_id =id)
       

    







    