from django.shortcuts import render,redirect,get_object_or_404
from django.db import transaction
from .models import Cart,Cartitem,Product
from .models import Cart, Cartitem, Product   # ONLY THESE
from orders.models import Order, OrderItem    # IMPORT FROM orders app


from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required(login_url="/login/")
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart_detail.html', {'cart': cart, 'items': items, 'total': total})


@login_required(login_url="/login/")
def add_to_cart(request,productid):
    product=get_object_or_404(Product,id=productid)
    cart,created=Cart.objects.get_or_create(user=request.user)
    cart_item,created=Cartitem.objects.get_or_create(cart=cart,product=product)
    if not created:
        cart_item.quantity+=1
        cart_item.save()
        
    return redirect('cart_detail')
@login_required(login_url="/login/")
def decrease_from_cart(request, productid):
    product = get_object_or_404(Product, id=productid)
    cart, created = Cart.objects.get_or_create(user=request.user)

    try:
        cart_item = Cartitem.objects.get(cart=cart, product=product)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    except Cartitem.DoesNotExist:
        pass

    return redirect('cart_detail')
@login_required(login_url="/login/")
def remove_from_cart(request, productid):
    product = get_object_or_404(Product, id=productid)
    cart, created = Cart.objects.get_or_create(user=request.user)

    try:
        cart_item = Cartitem.objects.get(cart=cart, product=product)
        cart_item.delete()   # remove the whole product from the cart
    except Cartitem.DoesNotExist:
        pass

    return redirect('cart_detail')


@login_required
def checkout(request):
    cart = Cart.objects.get(user=request.user)
    if request.method == "POST":
        with transaction.atomic():
            # create order (PENDING)
            order = Order.objects.create(
                user=request.user,
                total_price=cart.get_total_price(),
                payment_method=request.POST.get('payment_method', 'COD'),
                payment_status='PENDING'
            )

            # move cart items to order items
            for item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity,
                    price=item.product.price
                )

            # optional: empty cart AFTER creating order
            cart.items.all().delete()

            # store order id in session so payment view knows which order we're paying
            request.session['current_order_id'] = order.id

        return redirect('payment')  # payment view handles the rest

    return render(request, "checkout.html", {"cart": cart})