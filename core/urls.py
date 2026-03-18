from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
#urlconfig
path('',TemplateView.as_view(template_name ='core/index.html'))
]