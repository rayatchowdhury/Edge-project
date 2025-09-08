"""
Bookstore views for order processing and catalog display.

Refactored from original views to use Django models and improved error handling.
"""
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.db import transaction
from .models import Book, Order, OrderItem
from edge.utils import validate_isbn, format_currency
import uuid


def catalog_view(request):
    """Display the book catalog with order form."""
    books = Book.objects.all()
    context = {
        'books': books,
        'title': 'Online Bookstore - Catalog'
    }
    return render(request, 'bookstore/catalog.html', context)


def process_order(request):
    """Process customer order with validation and discount calculation."""
    if request.method != 'POST':
        return HttpResponse("Method not allowed", status=405)
    
    order_data = {}
    # Extract order data from form submission
    for key, value in request.POST.items():
        if key.startswith('isbn_') and value.strip():
            isbn_num = key.replace('isbn_', '')
            quantity_key = f'quantity_{isbn_num}'
            quantity_val = request.POST.get(quantity_key, '').strip()
            if quantity_val:
                order_data[value.strip()] = quantity_val

    if not order_data:
        messages.error(request, "No items selected for order.")
        return catalog_view(request)

    # Process order with database transaction for consistency
    try:
        with transaction.atomic():
            order = Order.objects.create(
                order_id=str(uuid.uuid4())[:8].upper()
            )
            
            receipt_lines = []
            total_amount = 0
            
            for isbn, quantity_str in order_data.items():
                # Validate quantity
                try:
                    quantity = int(quantity_str)
                    if quantity <= 0:
                        raise ValueError("Quantity must be positive")
                except ValueError:
                    receipt_lines.append(f"Error: Invalid quantity '{quantity_str}' for ISBN {isbn}")
                    continue
                
                # Validate ISBN format using shared utility
                if not validate_isbn(isbn):
                    receipt_lines.append(f"Error: Invalid ISBN format '{isbn}'")
                    continue
                
                # Find book in catalog
                try:
                    book = Book.objects.get(isbn=isbn)
                except Book.DoesNotExist:
                    receipt_lines.append(f"Error: Book with ISBN {isbn} not found")
                    continue
                
                # Create order item (discount logic handled in model save method)
                order_item = OrderItem.objects.create(
                    order=order,
                    book=book,
                    quantity=quantity,
                    unit_price=book.price
                )
                
                total_amount += order_item.line_total
                
                # Add to receipt
                discount_text = " (10% discount applied)" if order_item.discount_applied else ""
                receipt_lines.append(
                    f"{book.title} - ISBN: {isbn}, Qty: {quantity}, "
                    f"Unit: {format_currency(book.price)}, "
                    f"Total: {format_currency(order_item.line_total)}{discount_text}"
                )
            
            # Update order total
            order.total_amount = total_amount
            order.save()
            
            if receipt_lines and not any("Error:" in line for line in receipt_lines):
                messages.success(request, f"Order {order.order_id} processed successfully!")
            
            context = {
                'order': order,
                'receipt_lines': receipt_lines,
                'total_amount': total_amount,
                'title': 'Order Receipt'
            }
            return render(request, 'bookstore/receipt.html', context)
    
    except Exception as e:
        messages.error(request, f"Error processing order: {str(e)}")
        return catalog_view(request)
