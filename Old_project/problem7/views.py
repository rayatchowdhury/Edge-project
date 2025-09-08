from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """
    Main home page that provides navigation to all problem solutions.
    """
    context = {
        'title': 'EDGE Project - Mid Term Examination Problems',
        'problems': [
            {
                'number': '01',
                'title': 'Online Bookstore',
                'description': 'Process customer orders with ISBN validation, pricing, and discounts',
                'url': '/bookstore/',
                'status': 'Complete'
            },
            {
                'number': '02',
                'title': 'Inventory Management System',
                'description': 'Track stock levels and generate restock alerts for SKU management',
                'url': '/inventory/',
                'status': 'Complete'
            },
            {
                'number': '03',
                'title': 'Student Grade Analyzer',
                'description': 'Process student scores and generate grade reports with statistics',
                'url': '/student_analyzer/',
                'status': 'Complete'
            },
            {
                'number': '04',
                'title': 'Event Scheduler with Conflict Detection',
                'description': 'Add events to calendar with time overlap validation',
                'url': '/event_scheduler/',
                'status': 'Complete'
            },
            {
                'number': '05',
                'title': 'Log File Analyzer',
                'description': 'Process server logs and summarize error frequencies',
                'url': '/log_analyzer/',
                'status': 'Complete'
            },
            {
                'number': '06',
                'title': 'E-Commerce Coupon Engine',
                'description': 'Apply coupon codes to shopping cart and calculate final bill',
                'url': '/chatbot/',
                'status': 'Complete'
            },
            {
                'number': '07',
                'title': 'Sensor Data Aggregator',
                'description': 'Monitor temperature readings and detect anomalies',
                'url': '/sensor_monitor/',
                'status': 'Complete'
            }
        ]
    }
    return render(request, 'problem7/home.html', context)
