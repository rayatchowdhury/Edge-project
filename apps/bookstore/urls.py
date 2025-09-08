"""
URL patterns for bookstore app.

Simplified routing with clear endpoint names.
"""
from django.urls import path
from . import views

app_name = 'bookstore'

urlpatterns = [
    path('', views.catalog_view, name='catalog'),
    path('order/', views.process_order, name='process_order'),
]
