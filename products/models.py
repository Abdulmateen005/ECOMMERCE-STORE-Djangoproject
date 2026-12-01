from django.db import models
from django.utils.text import slugify
class Category(models.Model):
    name=models.CharField(max_length=100,unique=True)
    slug=models.SlugField(unique=True)


class Product(models.Model):
    category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True,blank=True)
    name=models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)  
    description=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    stock=models.IntegerField()
    image=models.ImageField(upload_to="products/",null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def save(self, *args, **kwargs):
        if not self.slug:
          self.slug = slugify(self.name)   # auto create slug from name
        super().save(*args, **kwargs)
