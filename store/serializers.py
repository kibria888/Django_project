from rest_framework import serializers
from decimal import  Decimal
from .models import Product ,Collection ,Review,Cart,CartItem,Customer
from django.db.models.aggregates import Count ,Max ,Min,Avg,Sum


class CollectionSerializer(serializers.ModelSerializer) :
    # annonate ,aggregate egulo view tw kaaj kore serializer e na 
    product_count = serializers.IntegerField(read_only = True)
    featured_product = serializers.StringRelatedField(read_only=True)

    
    class Meta:
        model = Collection
        fields = ['id' ,'title','featured_product','product_count']

    


class ProductSerializer(serializers.ModelSerializer):
    # Keep explicit definitions for customized fields
    price = serializers.DecimalField(
        max_digits=6, 
        decimal_places=2, 
        source='unit_price'
    )
    price_with_tax = serializers.SerializerMethodField(method_name='taxed_price')
    
    collection = serializers.PrimaryKeyRelatedField(
         queryset = Collection.objects.all()) #this queryset is  a built in word . cant change )

    class Meta:
        model = Product
        # Include the inferred fields (id, title) and your custom ones
        fields = ['id', 'title', 'price', 'price_with_tax', 'collection' ,'slug', 'description','inventory']
   
    def taxed_price(self , product: Product):
        return product.unit_price * Decimal(1.1)
    


    
    #example of related_fields :
    # 1.collection = serializers.PrimaryKeyRelatedField(
    #  queryset = Collection.objects.all() #this queryset is  a built in word . cant change )

    #2.collection = serializers.StringRelatedField()

    #3.collection = CollectionSerializer()eitar jonno o related_field use kora lage 
    
    #4.this is to make the collection as a url
    # collection = serializers.HyperlinkedRelatedField(
    #   queryset=Collection.objects.all(),
    #   view_name='collection-detail')
    




class ReviewSerializer(serializers.ModelSerializer):
    product =  serializers.CharField(max_length=255,read_only =True)
    class Meta:
        model = Review
        fields = ['id','product','name','date','description']

    def create(self,validated_data):
        product_id = self.context['product_id']
        return Review.objects.create(product_id = product_id , **validated_data)
    #ei return deya must

class SimpleProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','title','unit_price']


class CartItemSerializer(serializers.ModelSerializer):
    product= SimpleProductSerializer()
    price = serializers.SerializerMethodField()


    def get_price(self,cart_item:CartItem):

        return cart_item.product.unit_price * cart_item.quantity

    class Meta:
        model =CartItem
        fields = ['id','product','quantity','price']






               
class CartSerializer(serializers.ModelSerializer):
    id=serializers.UUIDField(read_only = True)
    items = CartItemSerializer(many = True,read_only = True) 
    total_price =serializers.SerializerMethodField(read_only = True)
    
    def get_total_price(self,cart:Cart):
        return sum([item.quantity *item.product.unit_price for item in cart.items.all()])  # type: ignore
    class Meta:
        model = Cart
        fields =['id','items','total_price']
        

class AddCartItemSerializer(serializers.ModelSerializer):
    product_id  =serializers.IntegerField()
    def validate_product_id(self,value): #ei function taa puropuri clear na ..eita aro deeply sikhte hobe 
        if not Product.objects.filter(pk = value).exists():
            raise serializers.ValidationError("this product_id doesnt exist") 
        return value
    def save(self, **kwargs):
        assert self.validated_data is not None
        product_id = self.validated_data['product_id']  # type: ignore
        quantity = self.validated_data['quantity']  # type: ignore
        cart_id = self.context['cart_id']
        try:
            cart_item = CartItem.objects.get(cart_id = cart_id ,product_id = product_id)
            cart_item.quantity +=quantity
            self.instance = cart_item.save() 

        except CartItem.DoesNotExist:
            self.instance = CartItem.objects.create(cart_id = cart_id ,**self.validated_data)  # type: ignore
        return self.instance 



    class Meta:
        model = CartItem
        fields = ['id','product_id','quantity']

class UpdateCartItemSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = CartItem
        fields = ['quantity']


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id','user','phone','birth_date','membership']
