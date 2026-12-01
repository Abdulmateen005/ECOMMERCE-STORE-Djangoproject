from django import forms
from .models import Product


class productform(forms.ModelForm):
    class Meta:
        model=Product
        fields=["category", "name", "description", "price", "stock", "image"]