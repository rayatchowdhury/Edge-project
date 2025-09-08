from django.urls import path
from . import views

app_name = 'event_scheduler'

urlpatterns = [
    path('', views.event_list, name='list'),
]
