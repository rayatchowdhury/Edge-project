"""
Main URL Configuration for EDGE Project

Centralized routing that includes all app URLs with clean namespacing.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    # Admin interface
    path('admin/', admin.site.urls),
    
    # Home page
    path('', views.home, name='home'),
    
    # App URLs - organized by functionality
    path('bookstore/', include('apps.bookstore.urls', namespace='bookstore')),
    path('inventory/', include('apps.inventory.urls', namespace='inventory')),
    path('student-analyzer/', include('apps.student_analyzer.urls', namespace='student_analyzer')),
    path('events/', include('apps.event_scheduler.urls', namespace='events')),
    path('logs/', include('apps.log_analyzer.urls', namespace='logs')),
    path('coupons/', include('apps.chatbot.urls', namespace='coupons')),  # Renamed for clarity
    path('sensors/', include('apps.sensor_monitor.urls', namespace='sensors')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
