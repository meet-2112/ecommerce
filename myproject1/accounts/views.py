from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Product
from django.contrib.auth import logout


def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Username check
        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists!"
            )

            return redirect("register")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            "Account Created Successfully!"
        )

        return redirect("login")

    return render(request, "register.html")


def user_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("home")

        messages.error(
            request,
            "Invalid Username or Password"
        )

    return render(request, "login.html")


def home(request):
    return render(request, "home.html")

def products(request):
    return render(request, "products.html")

def contact(request):
    return render(request, "contact.html")

def profile(request):
    return render(request, "profile.html")



def user_logout(request):
    logout(request)
    return redirect("home")

def products(request):

    all_products = Product.objects.all()

    return render(
        request,
        "products.html",
        {"products": all_products}
    )