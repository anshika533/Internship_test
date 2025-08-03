from django.contrib import admin
from .models import Product, Order

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'stock', 'created_at']
    search_fields = ['name']
    list_filter = []

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_no', 'product', 'quantity', 'created_at']
    search_fields = ['order_no', 'product__name']
    list_filter = (
        'product',
        ('created_at', admin.DateFieldListFilter),  # Filters by day, month, year
    )
    date_hierarchy = 'created_at'

    readonly_fields = ('order_no',)  # Make order_no readonly in admin form
