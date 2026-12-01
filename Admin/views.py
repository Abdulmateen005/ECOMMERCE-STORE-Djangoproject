
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:
            login(request, user)
            return redirect('/add_product/')   # ✅ Takes admin to product form
        else:
            messages.error(request, "Invalid admin credentials!")

    return render(request, 'adminlogin.html')  # ✅ show login page (NOT add_product.html)

def admin_dashboard(request):
    if 'admin_id' not in request.session:   # ✅ Protect dashboard
        return redirect('admin_login')
    
    return render(request, 'adminlogin.html')

def logout_admin(request):
   logout(request)
   return redirect('/admin_login/')