from django.urls import path
from . import views

urlpatterns = [
    path('analyze/', views.analyze_log_file, name='analyze_log_file'),
]
