"""
Main views for EDGE Project

Handles the home page with navigation to all problem solutions.
"""
from django.shortcuts import render


def home(request):
    """Home page with navigation to all 7 problem solutions."""
    context = {
        'title': 'EDGE Project - Problem Solutions',
        'subtitle': 'Mawlana Bhashani Science and Technology University',
        'problems': [
            {
                'number': '01',
                'title': 'Online Bookstore',
                'description': 'Process customer orders with ISBN validation, pricing, and discounts',
                'url': '/bookstore/',
                'icon': '📚',
            },
            {
                'number': '02',
                'title': 'Inventory Management',
                'description': 'Track stock levels and generate restock alerts for SKU management',
                'url': '/inventory/',
                'icon': '📦',
            },
            {
                'number': '03',
                'title': 'Student Grade Analyzer',
                'description': 'Process student scores and generate grade reports with statistics',
                'url': '/student-analyzer/',
                'icon': '📊',
            },
            {
                'number': '04',
                'title': 'Event Scheduler',
                'description': 'Schedule events with automatic time conflict detection',
                'url': '/events/',
                'icon': '📅',
            },
            {
                'number': '05',
                'title': 'Log File Analyzer',
                'description': 'Process server logs and analyze error frequencies',
                'url': '/logs/',
                'icon': '📋',
            },
            {
                'number': '06',
                'title': 'Coupon Engine',
                'description': 'Apply coupon codes to shopping cart and calculate discounts',
                'url': '/coupons/',
                'icon': '🎫',
            },
            {
                'number': '07',
                'title': 'Sensor Monitor',
                'description': 'Monitor temperature readings and detect anomalies',
                'url': '/sensors/',
                'icon': '🌡️',
            }
        ]
    }
    return render(request, 'home.html', context)
