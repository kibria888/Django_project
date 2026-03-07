from django.conf import settings
from store.models import Customer,Order
from django.dispatch import receiver
from django.db.models.signals import post_save
from .__init__ import order_created

@receiver(post_save,sender =settings.AUTH_USER_MODEL)
def create_customer_for_new_user(sender ,**kwargs):
    if kwargs['created']:
        Customer.objects.create(user = kwargs['instance'])



@receiver(order_created,sender = Order)
def on_order_created(sender,order,**kwargs):
    print(order.payment_status)
