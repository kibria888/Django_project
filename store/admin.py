from django.contrib import admin ,messages
from django.contrib.contenttypes.admin import GenericTabularInline
from django.db.models import ProtectedError
from . import models 
from tags.models import TagItem
from django.db.models import Count
from django.utils.html import format_html ,urlencode
from django.utils.http import  urlencode
from django.urls import reverse 

# Register your models here.

class ExpenceFilter(admin.SimpleListFilter):
    title = 'Expencivity' #filter e 'By' er porer part 
    parameter_name = 'value' # url level e jei value ta show hobe like " ?value= "
    def lookups(self,request,model_admin): #why request ,model_admin is used ??
        return  [
            ('<50' ,'cheap'),
            ('>50' ,'expencive')
        ]
    def queryset(self,request,queryset):
        if self.value() == '<50':
            return queryset.filter(unit_price__lt = 50)
        elif self.value() == '>50': 
            return queryset.filter(unit_price__gte = 50)
        return queryset

class InventoryFilter(admin.SimpleListFilter):
    title = 'Inventory Status'
    parameter_name = 'inventory'

    def lookups(self ,request , model_admin):
        return [
            ('<10' ,'low'),
            ('30>x>10' , 'adequate'),
            ('30>' ,'high')
        ]    
    def queryset(self , request,queryset):#2nd queryset kono built in word na eita just convention matro but 1st quesryset built in method of siplelsit class er...
        if self.value() =='<10':
            return queryset.filter(inventory__lt = 10)
        elif self.value() == '30>x>10':
            return queryset.filter(inventory__gt = 10 ,inventory__lt = 30)
        elif self.value() == '>30':
            return queryset.filter(inventory__gt = 30)
        else :
            return queryset
            



class ProductImageInline(admin.TabularInline):
    model = models.ProductImage
    readonly_fields = ['thumbnail']

    def thumbnail(self , instance):
        if instance.image.name  != '':
            return format_html(f'<img src ="{instance.image.url}" class = "thumbnail"\>')
        return ''

@admin.register(models.Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields  = {'slug': ['title'] } # vvi topic 
    inlines = [ProductImageInline]
    readonly_fields = ['description']
    search_fields = ['title']
    autocomplete_fields = ['collection'] #eita only tokhoni kaaj korbe jokhon .....CollectionAdmin must define "search_fields", because it's referenced by ProductAdmin.autocomplete_fields
    exclude = ['promotions']   #learn about read_only ,exclude ,fields
    actions = ['clear_inventory'] 
    list_display = ['title' , 'unit_price' ,'inventory_status','collection','featured' ,'expence_status'] #je column user dekhbe 
    list_editable = ['unit_price']
    list_per_page = 10
    list_filter = ['collection' , 'last_update',ExpenceFilter ,InventoryFilter]
    ordering  = ['inventory']
    list_select_related = ['collection']  #eita selet related er moto kaaj kore very importent concept to have

    def expence_status(self , product):
        if(product.unit_price >= 50):
            return 'expencive' 
        return 'cheap'

    def inventory_status(self ,product):
        if (product.inventory > 10):
            return 'Ok'
        else :
            return 'Low'
        
    def featured(self,Product):
        return Product.collection.featured_product   
    
    class Media:
       css  = {
           'all' :['store/style.css']
       } 
    


    @admin.action(description  = 'clear inventory')
    def clear_inventory(self ,request ,queryset)  : # here queryset is what field actually user selected   rows (not sure btw)
        
        try : # try use kora actually good practise karon erro to hotei pare 
            updat_count = queryset.update(inventory = 0) # koto gula project er upor kaaj hoilo seita display kore
            self.message_user(
                request , 
                f'{updat_count} products inventory has cleared', 
                messages.SUCCESS
                )
        except ProtectedError:
            self.message_user(
                request , 
                f'this cant be deleted ' ,
                messages.ERROR
            ) 

        except Exception :
            self.message_user(
                request ,
                f'some unknwon error occured' ,
                messages.ERROR
            )    




    

@admin.register(models.Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['user__first_name','user__last_name','membership','user__id']
    list_editable  = ['membership'] 
    list_select_related = ['user']
    search_fields= ['user__first_name__istartswith','user__last_name__iendswith']
    list_filter = ['membership'] 
    ordering  = ['user__first_name'] 
    list_per_page = 10
    search_help_text = "please search with first name " # improved things not in the tutorial
    

  
  

#most importent admin part check while revice
@admin.register(models.Collection)

class CollectionAdmin(admin.ModelAdmin):
    list_display =['title' , 'product_count']
    search_fields = ['title'] #auto completition on product er jonno eta importent 
   
    @admin.display(ordering  = '-product_count' ,description = 'count') # 
    def product_count(self ,Collection):
        urls = (
            reverse('admin:store_product_changelist') 
            +'?'
            +urlencode({'collection__id':str(Collection.id)})
            )
        return format_html('<a href="{}">{}</a>',urls,Collection.product_count)
        
    def get_queryset(self , request):
        queryset = super().get_queryset(request)
        queryset = queryset.annotate( product_count = Count('products'))
        return queryset
 




class OrderItemInline(admin.TabularInline):
    model = models.OrderItem #the most importrnt line jaar maddhome kon child er inline eita thik kora hoy
    autocomplete_fields = ['product']
    min_num = 1 #lowest number of product in a order 
    max_num =10 #highest number of product in a order 
    extra =2

@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline] # eitar maddhome child ke add kora hoy  
    autocomplete_fields = ['customer' ]
    list_display =  ['id' ,'customer' ,'placed_at','payment_status' ]
    list_per_page = 10
    ordering = ['placed_at']


