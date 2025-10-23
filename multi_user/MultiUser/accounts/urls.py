from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('register/',views.registration,name='register'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout'),

    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('customer_dashboard/',views.customer_dashboard,name='customer_dashboard'),
]