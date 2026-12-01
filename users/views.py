from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import *


def register(request):
    if request.method=="POST":
        firstname=request.POST.get("firstname")
        lastname=request.POST.get("lastname")
        username=request.POST.get("username")
        password=request.POST.get("password")
        city=request.POST.get("city")
        address=request.POST.get("address")
        phoneno=request.POST.get("phoneno")
        postalcode=request.POST.get("postalcode")
        user=User.objects.filter(username=username)
        if user.exists():
           messages.info(request,"username already exists.")
           return redirect('/register') 
        user=User.objects.create_user(
         first_name=firstname,
         last_name=lastname,
         username=username,
         password=password,
         
        )
        Profile.objects.create(
           user=user,
           city=city,
         address=address,
         phoneno=phoneno,
         postalcode=postalcode,  
        )
        user.save()
        messages.info(request,"Account created successfully.")
    return render(request,'register.html')
  
def login_page(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        if not User.objects.filter(username=username).exists():
           messages.info(request,"Invalid username")
           return redirect('/login/')
        user=authenticate(username=username,password=password)
        if user is None:
            messages.info(request,"Invalid password.")
        else:    
         login(request,user)  
         return redirect('/products/')  
    return render(request,'login.html')

def logout_page(request):
   logout(request)
   return redirect('/login/')
@login_required(login_url="/login/")
def profile_view(request):
   profile=Profile.objects.filter(user=request.user).first()
   context={'profile':profile}
   return render(request,'profile.html',context)
# Create your views here.
