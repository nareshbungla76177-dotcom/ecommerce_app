from django.urls import path
from . import views

urlpatterns = [
    path('test/', views.orders_test, name='orders_test'),
]