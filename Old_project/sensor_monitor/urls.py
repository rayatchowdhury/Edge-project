from django.urls import path
from . import views

app_name = 'sensor_monitor'

urlpatterns = [
    path('', views.home, name='home'),
    path('app/', views.index, name='index'),
    path('analyze/', views.analyze_sensors, name='analyze'),
    path('api/analyze/', views.api_analyze, name='api_analyze'),
]