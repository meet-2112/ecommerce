from django.shortcuts import render, redirect
from viewproduct.models import Product


from django.shortcuts import render, redirect


def add_to_cart(request, id):

    cart = request.session.get("cart")

    # Agar cart list ya koi aur type hai to naya dict bana do
    if not isinstance(cart, dict):
        cart = {}

    product_id = str(id)

    cart[product_id] = cart.get(product_id, 0) + 1

    request.session["cart"] = cart
    request.session.modified = True

    return redirect("cart")


def cart(request):
    cart_data = request.session.get("cart", {})

    items = []
    total = 0

    for product_id, qty in cart_data.items():

        try:
            product = Product.objects.get(id=product_id)

            subtotal = product.price * qty
            total += subtotal

            items.append({
                "product": product,
                "qty": qty,
                "subtotal": subtotal
            })

        except Product.DoesNotExist:
            pass

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })


def increase_cart(request, id):

    cart = request.session.get("cart", {})

    product_id = str(id)

    if product_id in cart:
        cart[product_id] += 1

    request.session["cart"] = cart

    return redirect("cart")


def decrease_cart(request, id):

    cart = request.session.get("cart", {})

    product_id = str(id)

    if product_id in cart:

        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    request.session["cart"] = cart

    return redirect("cart")


def remove_cart(request, id):

    cart = request.session.get("cart", {})

    product_id = str(id)

    if product_id in cart:
        del cart[product_id]

    request.session["cart"] = cart

    return redirect("cart")

def checkout(request):
    cart = request.session.get("cart", {})

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
        })

    return render(request, "checkout.html", {
        "cart_items": cart_items,
        "total": total,
    })