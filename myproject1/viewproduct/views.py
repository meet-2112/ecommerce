from django.shortcuts import render, get_object_or_404
from .models import Product

def home(request):

    category = request.GET.get("category")
    sort = request.GET.get("sort")

    products = Product.objects.all()

    # Category Filter
    if category:
        products = products.filter(category=category)

    # Sorting
    if sort == "low":
        products = products.order_by("price")

    elif sort == "high":
        products = products.order_by("-price")

    elif sort == "name":
        products = products.order_by("name")

    elif sort == "zname":
        products = products.order_by("-name")

    elif sort == "new":
        products = products.order_by("-id")

    return render(request, "products.html", {
        "products": products
    })


def product_details(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, "product_details.html", {
        "product": product
    })