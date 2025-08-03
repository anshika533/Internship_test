from django.urls import path
from . import views

urlpatterns = [
    path('orders/', views.all_orders, name='all_orders'),
]
