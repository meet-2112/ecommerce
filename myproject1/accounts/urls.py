from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),

    path('products/', views.products, name='products'),

    path(
        'product/<int:id>/',
        views.product_details,
        name='product_details'
    ),

   
    path('profile/', views.profile, name='profile'),
    
    path('logout/', views.user_logout, name='logout'),
    path("myprofile/", views.myprofile, name="myprofile"),
    
]