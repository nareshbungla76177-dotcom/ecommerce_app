from django.urls import path
from . import views

urlpatterns = [
    path("list/", views.product_list, name="product_list"),
    path("<int:pk>/", views.product_detail, name="product_detail"),
    path("<int:pk>/edit/", views.product_edit, name="product_edit"),
    path("product/<int:pk>/delete/", views.delete_product, name="delete_product"),
]