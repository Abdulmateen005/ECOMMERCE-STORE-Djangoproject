from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from .models import Category,Product
from .forms import productform
from reviews.forms import ReviewForm

def product_list(request):
    products=Product.objects.all()
    context={"products":products}
    return render(request,'product_list.html',context)

def product_detail(request,slug):
    product=get_object_or_404(Product,slug=slug)
    reviews = product.reviews.filter(approved=True)  # only approved ones
    form = ReviewForm() 
    context = {
        'product': product,
        'reviews': reviews,
        'review_form': form,
    }
    return render(request,'product_detail.html',context)


def add_product(request):
    if request.method=="POST":
        form=productform(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("product_list")  
    else:
      form=productform()

    context={"form":form}     
    return render(request,'add_product.html',context)