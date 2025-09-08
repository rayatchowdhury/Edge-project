from django.shortcuts import render
from django.http import HttpResponse

# Catalog of books (ISBN -> price)
BOOK_CATALOG = {
    "9780321765723": {"title": "Python Crash Course", "price": 25.00},
    "9781492032648": {"title": "Learning Python", "price": 30.50},
    "9780134757272": {"title": "Clean Code", "price": 20.00},
    "9780596007973": {"title": "Head First Python", "price": 15.75},
    "9780132350884": {"title": "The Pragmatic Programmer", "price": 35.00},
    "9780201616224": {"title": "Design Patterns", "price": 28.00},
    "9781617290459": {"title": "Flask Web Development", "price": 22.50},
    "9781788835885": {"title": "Django for Beginners", "price": 27.00},
}

def validate_isbn(isbn):
    """
    Validates that the ISBN is a 13-character numeric string.
    """
    return len(isbn) == 13 and isbn.isdigit()

def calculate_line_total(quantity, unit_price):
    """
    Calculates the line total (quantity × unit price).
    """
    return quantity * unit_price

def apply_discount(line_total, quantity):
    """
    Applies a 10% discount on any line where quantity > 3.
    """
    if quantity > 3:
        return line_total * 0.90
    return line_total

def process_order(order_data):
    """
    Processes an order, calculates totals, and generates a receipt.
    order_data is a dictionary where keys are ISBNs and values are quantities.
    """
    receipt_lines = []
    overall_total = 0.0

    for isbn, quantity_str in order_data.items():
        try:
            quantity = int(quantity_str)
        except ValueError:
            receipt_lines.append(f"Error: Invalid quantity '{quantity_str}' for ISBN {isbn}. Skipping.")
            continue

        if not validate_isbn(isbn):
            receipt_lines.append(f"Error: Invalid ISBN format '{isbn}'. Skipping.")
            continue

        if isbn not in BOOK_CATALOG:
            receipt_lines.append(f"Error: ISBN {isbn} not found in catalog. Skipping.")
            continue

        unit_price = BOOK_CATALOG[isbn]["price"]
        line_total_before_discount = calculate_line_total(quantity, unit_price)
        line_total_after_discount = apply_discount(line_total_before_discount, quantity)
        overall_total += line_total_after_discount

        receipt_lines.append(
            f"ISBN: {isbn}, Quantity: {quantity}, Unit Price: ${unit_price:.2f}, "
            f"Line Total: ${line_total_after_discount:.2f}"
        )

    return receipt_lines, overall_total

def order_form(request):
    """
    Displays the order form.
    """
    context = {
        'book_catalog': BOOK_CATALOG
    }
    return render(request, 'bookstore/order_form.html', context)

def submit_order(request):
    """
    Handles the submission of an order.
    """
    if request.method == 'POST':
        order_data = {}
        for key, value in request.POST.items():
            if key.startswith('isbn_') and value.strip():
                isbn_num = key.replace('isbn_', '')
                quantity_key = f'quantity_{isbn_num}'
                quantity_val = request.POST.get(quantity_key, '').strip()
                if quantity_val:
                    order_data[value.strip()] = quantity_val # value is the ISBN, quantity_val is the quantity

        receipt_lines, overall_total = process_order(order_data)

        context = {
            'receipt_lines': receipt_lines,
            'overall_total': overall_total,
        }
        return render(request, 'bookstore/receipt.html', context)
    return HttpResponse("Method not allowed", status=405)
