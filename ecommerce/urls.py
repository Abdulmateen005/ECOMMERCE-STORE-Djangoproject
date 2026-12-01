"""
URL configuration for ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.urls import path
from django.conf.urls.static import static
from users.views import *
from products.views import *
from cart.views import*
from payments.views import*
from Admin.views import*
from reviews.views import*
from orders.views import*

urlpatterns = [
    path('admin/', admin.site.urls),
    path('profile/',profile_view,name='profile'),
   path('admin_login/', admin_login, name='admin_login'),
    path('admin_panel/', admin_dashboard, name='admin_dashboard'),
    path('logout_admin',logout_admin,name='logout_admin'),
    path('login/',login_page,name='login'),
    path('logout/',logout_page,name="logout"),
    path('register/',register,name='register'),
    path('', product_list, name='home'),
    path('products/',product_list,name='product_list'),
    path('add/',add_product,name='add_product'),
    path('add/<int:product_id>/', add_review, name='add_review'),
     path('success/<int:order_id>/', order_success, name='order_success'),
    path('my-orders/', my_orders, name='my_orders'),
    path('detail/<int:order_id>/', order_detail, name='order_detail'),
    path('cart/',cart_detail,name='cart_detail'),
    path('cart/<int:productid>/',add_to_cart,name='add_to_cart'),
    path('cart/decrease/<int:productid>/', decrease_from_cart, name='decrease_from_cart'),
   path('cart/remove/<int:productid>/',remove_from_cart, name='remove_from_cart'),
    path('checkout/', checkout, name='checkout'),
   
   path('checkout/',checkout,name='checkout'),
   path('payment/',payment_page,name='payment'),
    path('<slug:slug>/',product_detail,name='product_detail'),
]
  
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)