from django.db import models
from products.models import Product

class Review(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    name = models.CharField(max_length=100)
    rating = models.IntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)  # set False if you want moderation

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.product} - {self.name} ({self.rating})"
