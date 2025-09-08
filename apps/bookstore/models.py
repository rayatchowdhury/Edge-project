"""
Bookstore models for managing book catalog and orders.

Converted from in-memory dictionary to proper Django models for persistence.
"""
from django.db import models
from apps.common.models import TimestampedModel


class Book(TimestampedModel):
    """Book catalog model with ISBN validation and pricing."""
    isbn = models.CharField(max_length=13, unique=True, help_text="13-digit ISBN")
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        ordering = ['title']
    
    def __str__(self):
        return f"{self.title} ({self.isbn})"


class Order(TimestampedModel):
    """Customer order with line items."""
    order_id = models.CharField(max_length=20, unique=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"Order {self.order_id}"


class OrderItem(models.Model):
    """Individual line item in an order."""
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    line_total = models.DecimalField(max_digits=10, decimal_places=2)
    discount_applied = models.BooleanField(default=False)  # For quantity > 3 discount
    
    def save(self, *args, **kwargs):
        # Calculate line total and apply discount logic on save
        from decimal import Decimal
        base_total = self.quantity * self.unit_price
        if self.quantity > 3:
            self.line_total = base_total * Decimal('0.90')  # 10% discount
            self.discount_applied = True
        else:
            self.line_total = base_total
            self.discount_applied = False
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.book.title} x{self.quantity}"
