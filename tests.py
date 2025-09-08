"""
Test suite for bookstore app.

Tests the core business logic for order processing and ISBN validation.
"""
from django.test import TestCase, Client
from django.urls import reverse
from decimal import Decimal
from apps.bookstore.models import Book, Order, OrderItem
from edge.utils import validate_isbn


class BookstoreUtilsTestCase(TestCase):
    """Test shared utility functions."""
    
    def test_isbn_validation(self):
        """Test ISBN validation utility function."""
        # Valid ISBN
        self.assertTrue(validate_isbn("9780321765723"))
        
        # Invalid ISBNs
        self.assertFalse(validate_isbn("123"))  # Too short
        self.assertFalse(validate_isbn("12345678901234"))  # Too long
        self.assertFalse(validate_isbn("978032176572A"))  # Contains letters
        self.assertFalse(validate_isbn(None))  # None value
        self.assertFalse(validate_isbn(123))  # Not a string


class BookModelTestCase(TestCase):
    """Test Book model functionality."""
    
    def setUp(self):
        self.book = Book.objects.create(
            isbn="9780321765723",
            title="Test Book",
            price=Decimal("25.99")
        )
    
    def test_book_creation(self):
        """Test book model creation and string representation."""
        self.assertEqual(str(self.book), "Test Book (9780321765723)")
        self.assertEqual(self.book.price, Decimal("25.99"))


class OrderProcessingTestCase(TestCase):
    """Test order processing business logic."""
    
    def setUp(self):
        self.client = Client()
        self.book = Book.objects.create(
            isbn="9780321765723",
            title="Python Crash Course",
            price=Decimal("25.00")
        )
    
    def test_order_item_discount_logic(self):
        """Test that 10% discount is applied for quantity > 3."""
        order = Order.objects.create(order_id="TEST001")
        
        # Quantity <= 3: No discount
        item1 = OrderItem.objects.create(
            order=order,
            book=self.book,
            quantity=2,
            unit_price=self.book.price
        )
        expected_total = Decimal("50.00")  # 2 * 25.00
        self.assertEqual(item1.line_total, expected_total)
        self.assertFalse(item1.discount_applied)
        
        # Quantity > 3: 10% discount
        item2 = OrderItem.objects.create(
            order=order,
            book=self.book,
            quantity=5,
            unit_price=self.book.price
        )
        expected_total = Decimal("112.50")  # (5 * 25.00) * 0.90
        self.assertEqual(item2.line_total, expected_total)
        self.assertTrue(item2.discount_applied)
    
    def test_catalog_view(self):
        """Test that catalog view displays books correctly."""
        response = self.client.get(reverse('bookstore:catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Crash Course")
        self.assertContains(response, "9780321765723")


class EdgeProjectIntegrationTestCase(TestCase):
    """Integration tests for the overall project structure."""
    
    def test_home_page_loads(self):
        """Test that the home page loads and shows all apps."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "EDGE Project")
        self.assertContains(response, "Online Bookstore")
        self.assertContains(response, "Inventory Management")
