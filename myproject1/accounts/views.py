from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from viewproduct.models import Product


# Register
def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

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


# Login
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


# Home Page
def home(request):
    return render(request, "home.html")


# Products Page
def products(request):

    all_products = Product.objects.all()

    return render(
        request,
        "products.html",
        {
            "products": all_products
        }
    )


# Product Details Page
def product_details(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    return render(
        request,
        "product_details.html",
        {
            "product": product
        }
    )


# Contact Page
def contact(request):
    return render(request, "contact.html")


# Profile Page
def profile(request):
    return render(request, "profile.html")


# Logout
def user_logout(request):

    logout(request)

    return redirect("home")

#myprofile

@login_required
def myprofile(request):

    user = request.user

    return render(request, "myprofile.html", {
        "user": user
    })