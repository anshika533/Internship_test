from django.shortcuts import render
from .models import Order
from django.utils.dateparse import parse_date

def all_orders(request):
    orders = Order.objects.select_related('product').all()

    # Filter by product id
    product_id = request.GET.get('product')
    if product_id:
        orders = orders.filter(product_id=product_id)

    # Filter by date range (you can extend this to month/year)
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    if start_date:
        orders = orders.filter(created_at__date__gte=parse_date(start_date))
    if end_date:
        orders = orders.filter(created_at__date__lte=parse_date(end_date))

    # Pass products for filter dropdown
    from .models import Product
    products = Product.objects.all()

    return render(request, 'orders.html', {
        'orders': orders,
        'products': products,
        'selected_product': product_id,
        'start_date': start_date,
        'end_date': end_date,
    })
