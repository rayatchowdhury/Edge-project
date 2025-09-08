from django.shortcuts import render, redirect
from .models import Product

def inventory_list(request):
    products = Product.objects.all()
    return render(request, 'inventory/inventory_list.html', {'products': products})

def check_stock(request):
    threshold = int(request.GET.get('threshold', 10))  # Default threshold
    low_stock_products = Product.objects.filter(qty__lt=threshold)
    return render(request, 'inventory/low_stock_alert.html', {'low_stock_products': low_stock_products, 'threshold': threshold})

def restock_item(request):
    if request.method == 'POST':
        sku = request.POST.get('sku')
        amount = int(request.POST.get('amount'))
        try:
            product = Product.objects.get(sku=sku)
            if amount > 0:
                product.qty += amount
                product.save()
                message = f"Successfully restocked {product.name}. New quantity: {product.qty}"
            else:
                message = "Amount must be greater than 0."
        except Product.DoesNotExist:
            message = "SKU does not exist."
        return render(request, 'inventory/restock_result.html', {'message': message})
    return render(request, 'inventory/restock_form.html')