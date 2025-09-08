from django.urls import path
from . import views

urlpatterns = [
    path('inventory/', views.inventory_list, name='inventory_list'),
    path('inventory/check_stock/', views.check_stock, name='check_stock'),
    path('inventory/restock/', views.restock_item, name='restock_item'),
]
