from django.shortcuts import render
from ordersapp.models import Product, Order


def home(request):
   return render(request, 'home.html')

