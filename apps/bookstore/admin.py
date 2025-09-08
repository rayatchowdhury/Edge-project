"""
Admin configuration for bookstore app.

Provides Django admin interface for managing books and orders.
"""
from django.contrib import admin
from .models import Book, Order, OrderItem


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'isbn', 'price', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'isbn']
    ordering = ['title']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['line_total', 'discount_applied']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'total_amount', 'created_at']
    list_filter = ['created_at']
    search_fields = ['order_id']
    readonly_fields = ['order_id', 'total_amount']
    inlines = [OrderItemInline]
