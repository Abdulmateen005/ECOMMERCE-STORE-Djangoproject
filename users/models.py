from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    phoneno=models.CharField(max_length=11)
    address=models.TextField(null=True,blank=True)
    city=models.CharField(max_length=20)
    postalcode=models.CharField(max_length=6)



# Create your models here.
