"""
URL configuration for storferont project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static 
from django.contrib import admin
from django.urls import path , include
import debug_toolbar
#hello
admin.site.site_header = 'storefront Admin ' 
admin.site.index_title = 'dokaan'
urlpatterns = [
    path('',include('core.urls')),
    path('admin/', admin.site.urls),
    path('playground/',include('playground.urls')), #added by me mane playground e gele sei url playground app er url e ache 
    path('store/',include('store.urls')),
    path('__debug__/',include(debug_toolbar.urls)) ,# debug toolbar debugging e kaaje lage 
    path('auth/',include('djoser.urls')), # eita actually read level er data dey like auth/users +auth/users/me or id btw pass reset eo lage
    path('auth/', include('djoser.urls.jwt')) # eita login level er info dey like auth/jwt/create or refresh or verify eigula dey
]

if settings.DEBUG: # sudhu matro devolopment phase ei amra image django diye handle korai tai debug thaka joruri
    urlpatterns +=  static(settings.MEDIA_URL ,document_root = settings.MEDIA_ROOT) # jehetu media kono apps na tai url patterns diye directly load korte parbo na onno app er moto 
# age amader static function diye eita ke normal korte hobe then amra eita url e access korte parbo ..