from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers


router = DefaultRouter()
router.register('products',views.ProductViewSet,basename = "product")
router.register('collections',views.CollectionViewset)
router.register('cart',views.CartviewSet)
router.register('customers',views.CustomerViewSet)
router.register('Orders',views.OrderViewSet,basename='Order')

products_router = routers.NestedDefaultRouter(router,'products',lookup = 'product')  #look up mainly search e use hoy example:pp.com/product/2/review eikhane look up er jonno hobe product_pk = 2
products_router.register('reviews',views.ReviewViewSet,basename= "product-reviews")
products_router.register('images',views.ProductImageViewSet,basename='product-image')

cart_router = routers.NestedDefaultRouter(router,'cart',lookup = 'cart')
cart_router.register('items',views.CartItemViewSet,basename ='cart-items')
#base name actually odrissho naam eita dekha jay na ...but get_queryset use korle eita deya mandatory

#order_router =  routers.NestedDefaultRouter(router,'order',lookup = 'order')
#order_router.register('items',views.OrderItemViewSet,basename ='order-items' )


urlpatterns = router.urls + cart_router.urls +products_router.urls #ei line ta valo vabe bujte hobe re

#urlconfig


#router.register('products',views.ProductViewSet,basename = "product") 1st prefix products aar basename product er parthokko bujte hobe 
#path('collections/<int:pk>/' ,views.collection_detail ,name = 'collection-detail')
#urls name == view_name 