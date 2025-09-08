from django.urls import path
from . import views

app_name = 'bookstore'

urlpatterns = [
    path('', views.order_form, name='order_form'),
    path('submit_order/', views.submit_order, name='submit_order'),
]