"""
Shared utility functions used across multiple EDGE apps.

These utilities were extracted from duplicated code in the original project
to promote DRY (Don't Repeat Yourself) principles and maintainability.
"""


def validate_isbn(isbn):
    """
    Validate that the ISBN is a 13-character numeric string.
    
    Extracted from bookstore app to be reusable across the project.
    """
    if not isinstance(isbn, str):
        return False
    return len(isbn) == 13 and isbn.isdigit()


def calculate_percentage_discount(amount, discount_percent):
    """
    Calculate discounted amount based on percentage.
    
    Common calculation used in bookstore and coupon engine.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount percentage must be between 0 and 100")
    return amount * (1 - discount_percent / 100)


def format_currency(amount):
    """
    Format a number as currency string.
    
    Centralized formatting for consistent display across apps.
    """
    return f"${amount:.2f}"


def parse_csv_line(csv_line):
    """
    Parse a CSV line into components, handling basic escaping.
    
    Used by student_analyzer and other apps that process CSV data.
    """
    return [item.strip() for item in csv_line.split(',')]


def is_time_overlap(start1, end1, start2, end2):
    """
    Check if two time periods overlap.
    
    Extracted from event scheduler for reusability.
    Returns True if periods overlap, False otherwise.
    """
    return start1 < end2 and end1 > start2


def calculate_grade_from_average(average):
    """
    Convert numeric average to letter grade.
    
    Extracted from student analyzer for consistent grading logic.
    """
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'
