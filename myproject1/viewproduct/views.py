from django.shortcuts import render, get_object_or_404
from .models import Product

def home(request):
    category = request.GET.get("category")

    if category:
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()

    return render(request, "products.html", {
        "products": products
    })


def product_details(request, id):
    product = get_object_or_404(Product, id=id)

    return render(request, "product_details.html", {
        "product": product
    })

