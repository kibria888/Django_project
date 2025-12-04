from django.urls import path
from . import views

urlpatterns = [
#urlconfig
path('hello/',views.say_hello)
]