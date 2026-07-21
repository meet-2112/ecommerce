from django.urls import path
from . import views

urlpatterns = [

    path("", views.order, name="order"),
    path("payment/", views.payment, name="payment"),
    path(
        "payment-success/",
        views.payment_success,
        name="payment_success"
    ),

]