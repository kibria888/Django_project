from django.db import models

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
    
    first_name = models.CharField(max_length = 255)
    last_name  = models.CharField (max_length = 255)
    email      = models.EmailField(max_length=254,unique=True)
    phone      = models.CharField(max_length = 255)
    birth_date = models.DateField(null=True)
    membership = models.CharField(max_length = 1 ,choices = MEMBERSHIP_CHOICES ,default = 'B')
    promotions = models.ManyToManyField(Promotion ,blank = True) # it is good to use blank with many to many relations 
    class Meta :
        indexes  = [
                      models.Index(fields =['last_name' , 'first_name'] )
        ] 
class Collection(models.Model):
    title            = models.CharField(max_length = 20 )
    featured_product = models.ForeignKey('Product',on_delete = models.SET_NULL ,null =True ,related_name = '+') 




class Product(models.Model):
    title       = models.CharField(max_length = 255)
    slug        = models.SlugField()
    description = models.TextField()
    unit_price       = models.DecimalField(max_digits=6,decimal_places = 2)
    inventory   = models.IntegerField()
    collection  = models.ForeignKey(Collection ,on_delete = models.PROTECT)



class Order(models.Model):
    PAYMENT_CONDITION =[
        ('P','Pending'),
        ('C','Complete'),
        ('F','Failed')
    ]
    placed_at      = models.DateTimeField(auto_now_add= True)
    payment_status = models.CharField(max_length = 1 ,choices = PAYMENT_CONDITION , default = 'P')
    customer       = models.ForeignKey(Customer ,on_delete = models.PROTECT)

class OrderItem(models.Model):
    order      = models.ForeignKey(Order,on_delete =models.CASCADE)
    product    = models.ForeignKey(Product , on_delete = models.PROTECT)
    quantity   = models.PositiveSmallIntegerField(default =1)
    unit_price = models.DecimalField(max_digits = 6 ,decimal_places = 2)

class Address(models.Model):
    # one to one connection with customer 
    street   = models.CharField(max_length = 25)
    city     = models.CharField(max_length = 25)
    customer = models.ForeignKey(Customer , on_delete =models.CASCADE )
    zip_code = models.CharField(max_length =20) 

class Cart(models.Model) :
    created_at = models.DateTimeField(auto_now_add =True) 

class CartItem(models.Model) :
      
    cart     = models.ForeignKey(Cart ,on_delete = models.CASCADE)  
    product  = models.ForeignKey(Product , on_delete = models.CASCADE)
    quantity = models.PositiveSmallIntegerField() 
