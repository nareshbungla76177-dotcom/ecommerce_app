from django.urls import path
from . import views

urlpatterns = [
    path("become-seller/", views.become_seller, name="become_seller"),

    path("seller/pending/", views.seller_pending, name="seller_pending"),

    path("seller/dashboard/", views.seller_dashboard, name="seller_dashboard"),

    path("seller/add-product/", views.add_product, name="add_product"),
]