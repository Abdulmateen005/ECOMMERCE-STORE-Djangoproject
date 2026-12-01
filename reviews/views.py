

# Create your views here.
from django.shortcuts import redirect, get_object_or_404, render
from django.urls import reverse
from .models import Review
from .forms import ReviewForm
from products.models import Product

def add_review(request, product_id):
    """
    Handle review submission for product with id=product_id.
    Public: does not require login.
    After save, redirect back to product detail (using slug).
    """
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.product = product
            # If you want to require moderation set approved=False here
            # rev.approved = False
            rev.save()
            # Redirect to product detail. Adjust name/arg if your product detail URL is different.
            return redirect('product_detail', slug=product.slug)
    # If GET (or invalid), redirect back to product detail (could show errors if desired)
    return redirect('product_detail', slug=product.slug)
