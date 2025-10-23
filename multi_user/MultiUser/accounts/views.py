from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import CustomUserCreationForm, LoginForm
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return render(request, 'home.html')
#user registration
def registration(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request, user)
            return redirect_user(user)
        else:
            # ❗ Add this part: return the form with errors if invalid
            return render(request, 'register.html', {'form': form})
    else:
        form = CustomUserCreationForm()
        return render(request,'register.html',{'form':form})
#user login 
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect_user(user)
        else:
            # ❗ Add this part: show errors on invalid login
            return render(request, 'login.html', {'form': form})
    else:
        form = LoginForm()
        return render(request,'login.html',{'form':form})
# user Logout
def user_logout(request):
    logout(request)
    return redirect('login')
#role-based redirection
def redirect_user(user):
    if user.user_type == 'admin':
        return redirect('admin_dashboard')
    
    else:
        return redirect('customer_dashboard')
#dashboards
@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
def customer_dashboard(request):
    return render(request, 'customer_dashboard.html')




