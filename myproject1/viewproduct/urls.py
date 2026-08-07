from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="products"),      # /products/

    path(
        "product/<int:id>/",
        views.product_details,
        name="product_details"
    ),
]