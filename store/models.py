from django.db import models
from django.core.validators import MinValueValidator , FileExtensionValidator#validation er jonno lage 
from uuid import uuid4
from django.conf import settings
from .validator import max_size_validator
 # Create your models here.


class Promotion(models.Model) :
    description = models.CharField(max_length = 255)
    discount    = models.FloatField() 


class Customer(models.Model):
    
    MEMBERSHIP_CHOICES =[

    ('B' , 'BRONZE'),
    ('S' , 'SILVER'),
    ('G' , 'GOLD')
    ]
    phone      = models.CharField(max_length = 255)
    birth_date = models.DateField(null=True)  #null is work for db only ...but user is force to give ...blank allow user not to give any value to a field
    membership = models.CharField(max_length = 1 ,choices = MEMBERSHIP_CHOICES ,default = 'B')
    promotions = models.ManyToManyField(Promotion ,blank = True) # it is good to use blank with many to many relations 
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='customer')
    class Meta :
       permissions = [
           ('view_history' ,'Can See Customer History')
       ]
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"
    
class Collection(models.Model):
    title            = models.CharField(max_length = 20 )
    featured_product = models.ForeignKey('Product',on_delete = models.SET_NULL ,null =True ,related_name = '+') 
    def __str__(self):
        return self.title
    class Meta:
        ordering = ['title']


class Product(models.Model):
    title       = models.CharField(max_length = 255)
    slug        = models.SlugField()
    description = models.TextField(null =True ,blank = True) 
    unit_price  = models.DecimalField(max_digits=6,
                                      decimal_places = 2 ,
                                      validators =[MinValueValidator(1)])
    inventory   = models.IntegerField(validators =[MinValueValidator(0)])
    last_update = models.DateTimeField(auto_now = True)
    collection  = models.ForeignKey(Collection ,on_delete = models.PROTECT,related_name='products')
    promotions  = models.ManyToManyField(Promotion)
    #promotions = models.ManyToManyField(Promotion, related_name='products')
    def __str__(self):
        return self.title
    class Meta:
        ordering = ['title']
class Order(models.Model):
    PAYMENT_CONDITION =[
        ('P','Pending'),
        ('C','Complete'),
        ('F','Failed')
    ]
    placed_at      = models.DateTimeField(auto_now_add= True)
    payment_status = models.CharField(max_length = 1 ,choices = PAYMENT_CONDITION , default = 'P')
    customer       = models.ForeignKey(Customer ,on_delete = models.PROTECT)

    class Meta:
        permissions = [
            ('class_order' ,'Can Cancel Order')

        ]


class  ProductImage(models.Model):
    product  = models.ForeignKey(Product ,on_delete=models.CASCADE ,related_name='images')
    image = models.FileField(upload_to='store/images',
                              validators=[max_size_validator])


 
class OrderItem(models.Model):
    order      = models.ForeignKey(Order,on_delete =models.CASCADE,related_name='items') # eikhane order Item child order parent 
    product    = models.ForeignKey(Product , on_delete = models.PROTECT)
    quantity   = models.PositiveSmallIntegerField(default =1 ,validators =[MinValueValidator(1)]) #ei validators doesnt work on inline systems 
    
    unit_price = models.DecimalField(max_digits = 6 ,decimal_places = 2)

class Address(models.Model):
    # one to one connection with customer 
    street   = models.CharField(max_length = 25)
    city     = models.CharField(max_length = 25)
    customer = models.ForeignKey(Customer , on_delete =models.CASCADE )
    zip_code = models.CharField(max_length =20) 

class Cart(models.Model) :
    id = models.UUIDField(primary_key=True,default=uuid4)
    created_at = models.DateTimeField(auto_now_add =True) 

class CartItem(models.Model) :
      
    cart     = models.ForeignKey(Cart ,on_delete = models.CASCADE,related_name = 'items')  
    product  = models.ForeignKey(Product , on_delete = models.CASCADE)
    quantity = models.PositiveSmallIntegerField() 
    class Meta:
        unique_together = [['product','cart']]


class Review(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,   related_name='reviews')
    name = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField(auto_now=True)


