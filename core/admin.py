from django.contrib import admin
from store.admin import ProductAdmin 
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from tags.models import  TagItem
from django.contrib.contenttypes.admin import GenericTabularInline
from .models import User 
from store.admin import ProductImageInline
from store.models import Product
# Register your models here.

# this app mainly created to extend playable app this is very small but yet importent concept to learn 
@admin.register(User)
class UserAdmin(BaseUserAdmin):
        add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "usable_password", "password1", "password2" ,"email","first_name","last_name"),
            },
        ),
    )





class TagInline(GenericTabularInline):
    model = TagItem
    autocomplete_fields = ['tag']

from store.models import Product


class CustomProductAdmin(ProductAdmin): 
    inlines = [TagInline,ProductImageInline]

admin.site.unregister(Product)
admin.site.register( Product ,CustomProductAdmin)    
    
#kheyal koro ..eikhane amra parent hisabe productAdmin nisi ...admin.model admin nei nai .. 
# karon amra chai admin.py(store) e define kora productadmin er sokol method or object somuho use korte chai just notun ekta inline add korchi ..nothing else     