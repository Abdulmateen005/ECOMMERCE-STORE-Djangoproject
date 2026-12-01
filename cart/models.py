from django.db import models
from products.models import Product
from django.contrib.auth.models import User


class Cart(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    created_on=models.DateTimeField(auto_now_add=True)
    def get_total_price(self):
        return sum(item.product.price * item.quantity for item in self.items.all())


class Cartitem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
