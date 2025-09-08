from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.inventory_list, name='list'),
    path('low-stock/', views.low_stock_report, name='low_stock'),
]
