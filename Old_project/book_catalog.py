# book_catalog.py
# In a real Django application, this data would likely be stored in a database model.
# For this script, we'll use a dictionary to represent the book catalog.

BOOK_CATALOG = {
    "9780596007126": {"title": "The Art of Computer Programming", "price": 85.50},
    "9780132350884": {"title": "Clean Code", "price": 45.25},
    "9780201835953": {"title": "The Mythical Man-Month", "price": 32.99},
    "9780735619678": {"title": "Code Complete", "price": 55.00},
    "9780135957059": {"title": "Pragmatic Programmer", "price": 48.75},
}

# order_processing.py
# This file will contain the core logic for processing customer orders.

def validate_isbn(isbn):
    """
    Validates if the ISBN is a 13-character numeric string.
    
    Args:
        isbn (str): The ISBN to validate.
        
    Returns:
        bool: True if the ISBN is valid, False otherwise.
    """
    return isinstance(isbn, str) and len(isbn) == 13 and isbn.isdigit()

def get_book_details(isbn, catalog):
    """
    Retrieves the book details from the catalog.
    
    Args:
        isbn (str): The ISBN of the book.
        catalog (dict): The book catalog.
        
    Returns:
        dict: The book details (title and price) or None if not found.
    """
    return catalog.get(isbn)

def calculate_order_details(order, catalog):
    """
    Processes an order, calculates totals, and applies discounts.
    
    Args:
        order (list): A list of tuples, where each tuple is (ISBN, quantity).
        catalog (dict): The book catalog.
        
    Returns:
        dict: A dictionary containing detailed order information.
    """
    order_summary = {
        'items': [],
        'subtotal': 0.0,
        'total_discount': 0.0,
        'grand_total': 0.0,
        'errors': []
    }
    
    for isbn, quantity in order:
        if not validate_isbn(isbn):
            order_summary['errors'].append(f"Invalid ISBN format: {isbn}")
            continue

        book_details = get_book_details(isbn, catalog)
        if not book_details:
            order_summary['errors'].append(f"Book with ISBN {isbn} not found in catalog.")
            continue
            
        unit_price = book_details['price']
        line_total = float(quantity) * unit_price
        
        discount = 0.0
        if quantity > 3:
            discount = line_total * 0.10
            
        final_line_total = line_total - discount
        
        order_summary['items'].append({
            'isbn': isbn,
            'title': book_details['title'],
            'quantity': quantity,
            'unit_price': unit_price,
            'line_total': line_total,
            'discount': discount,
            'final_line_total': final_line_total
        })
        
        order_summary['subtotal'] += line_total
        order_summary['total_discount'] += discount
        
    order_summary['grand_total'] = order_summary['subtotal'] - order_summary['total_discount']
    
    # Round all currency values to 2 decimal places for consistency
    order_summary['subtotal'] = round(order_summary['subtotal'], 2)
    order_summary['total_discount'] = round(order_summary['total_discount'], 2)
    order_summary['grand_total'] = round(order_summary['grand_total'], 2)
    for item in order_summary['items']:
        item['unit_price'] = round(item['unit_price'], 2)
        item['line_total'] = round(item['line_total'], 2)
        item['discount'] = round(item['discount'], 2)
        item['final_line_total'] = round(item['final_line_total'], 2)

    return order_summary

def generate_receipt(order_details):
    """
    Generates a formatted string receipt for an order.
    
    Args:
        order_details (dict): The processed order details.
        
    Returns:
        str: A formatted receipt.
    """
    receipt = "--- Online Bookstore Receipt ---\n\n"
    
    if order_details['errors']:
        receipt += "--- Order Errors ---\n"
        for error in order_details['errors']:
            receipt += f"- {error}\n"
        receipt += "----------------------\n\n"

    receipt += f"{'Title':<35} {'ISBN':<15} {'Qty':<5} {'Price':<10} {'Total':<10} {'Discount':<10} {'Final':<10}\n"
    receipt += "-" * 100 + "\n"
    
    for item in order_details['items']:
        receipt += (f"{item['title']:<35} {item['isbn']:<15} {item['quantity']:<5} "
                    f"${item['unit_price']:<9.2f} ${item['line_total']:<9.2f} "
                    f"${item['discount']:<9.2f} ${item['final_line_total']:<9.2f}\n")
                    
    receipt += "\n" + "-" * 100 + "\n"
    receipt += f"{'Subtotal:':>88} ${order_details['subtotal']:.2f}\n"
    receipt += f"{'Total Discount:':>88} ${order_details['total_discount']:.2f}\n"
    receipt += f"{'Grand Total:':>88} ${order_details['grand_total']:.2f}\n"
    receipt += "--- Thank you for your order! ---\n"
    
    return receipt

# main.py
# This is an example of how you would use the functions in a Django view or service.

def main():
    """
    Main function to simulate processing a customer order with user input.
    """
    customer_order = []
    
    print("--- Welcome to the Online Bookstore ---")
    print("Enter book ISBN and quantity. Type 'done' when you are finished.")
    
    while True:
        isbn_input = input("Enter book ISBN (or 'done'): ").strip()
        if isbn_input.lower() == 'done':
            break
            
        quantity_input = input("Enter quantity: ").strip()
        
        # Basic validation for quantity
        if not quantity_input.isdigit() or int(quantity_input) <= 0:
            print("Invalid quantity. Please enter a positive number.")
            continue
            
        customer_order.append((isbn_input, int(quantity_input)))
        print(f"Added book {isbn_input} to your order.\n")

    if not customer_order:
        print("No items in the order. Exiting.")
        return

    print("\nProcessing your order...")
    
    # In a Django app, you would import BOOK_CATALOG from book_catalog.py
    # and the processing functions from order_processing.py
    order_details = calculate_order_details(customer_order, BOOK_CATALOG)
    
    receipt = generate_receipt(order_details)
    
    print(receipt)

if __name__ == "__main__":
    main()
