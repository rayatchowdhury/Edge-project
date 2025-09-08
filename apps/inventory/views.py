from django.shortcuts import render
from .models import Product


def inventory_list(request):
    """Display all products with stock levels."""
    products = Product.objects.all()
    context = {
        'products': products,
        'title': 'Inventory Management'
    }
    return render(request, 'inventory/list.html', context)


def low_stock_report(request):
    """Show products below stock threshold."""
    threshold = int(request.GET.get('threshold', 5))
    low_stock_products = [p for p in Product.objects.all() if p.is_low_stock(threshold)]
    
    context = {
        'products': low_stock_products,
        'threshold': threshold,
        'title': 'Low Stock Report'
    }
    return render(request, 'inventory/low_stock.html', context)
