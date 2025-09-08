from django.urls import path
from . import views

app_name = 'log_analyzer'

urlpatterns = [
    path('', views.log_upload, name='upload'),
]
