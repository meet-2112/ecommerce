from django.shortcuts import render, redirect
from django.conf import settings
from .models import Order, OrderItem
from viewproduct.models import Product
import razorpay

client = razorpay.Client(
    auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    )
)

# Checkout
def order(request):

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
            "subtotal": subtotal
        })

    if request.method == "POST":

        request.session["customer"] = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "address": request.POST.get("address")
        }
        print(request.session["customer"])  
        return redirect("payment")

    context = {
        "cart_items": cart_items,
        "total": total
    }

    return render(request, "checkout.html", context)


# Razorpay Payment
def payment(request):

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("products")

    customer = request.session.get("customer", {})

    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        total += product.price * quantity

    razorpay_order = client.order.create({
        "amount": int(total * 100),
        "currency": "INR",
        "payment_capture": 1
    })

    request.session["razorpay_order_id"] = razorpay_order["id"]

    context = {
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "razorpay_order_id": razorpay_order["id"],
        "amount": razorpay_order["amount"],
        "total": total,

        # 👇 આ 3 line ઉમેરો
        "customer_name": customer.get("name"),
        "customer_email": customer.get("email"),
        "customer_address": customer.get("address"),
    }

    return render(request, "payment.html", context)

    request.session["razorpay_order_id"] = razorpay_order["id"]

    context = {
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "razorpay_order_id": razorpay_order["id"],
        "amount": razorpay_order["amount"],
        "total": total
    }

    return render(request, "payment.html", context)


# Payment Success
def payment_success(request):

    if request.method != "POST":
        return redirect("products")

    payment_id = request.POST.get("razorpay_payment_id")
    order_id = request.POST.get("razorpay_order_id")
    signature = request.POST.get("razorpay_signature")

    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET
        )
    )

    data = {
        "razorpay_order_id": order_id,
        "razorpay_payment_id": payment_id,
        "razorpay_signature": signature
    }

    try:
        client.utility.verify_payment_signature(data)

    except razorpay.errors.SignatureVerificationError:

        return render(request, "payment_failed.html")

    customer = request.session.get("customer")

    cart = request.session.get("cart", {})

    total = 0

    order = Order.objects.create(

        customer_name=customer["name"],

        customer_email=customer["email"],

        address=customer["address"],

        total_amount=0,

        payment_status="Paid",

        razorpay_order_id=order_id,

        razorpay_payment_id=payment_id,

        razorpay_signature=signature

    )

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity

        total += subtotal

        OrderItem.objects.create(

            order=order,

            product=product,

            quantity=quantity,

            price=product.price

        )

    order.total_amount = total

    order.save()

    request.session["cart"] = {}

    request.session.pop("customer", None)

    request.session.pop("razorpay_order_id", None)

    return render(
        request,
        "success.html",
        {
            "order": order
        }
    )
