from django.urls import path
from . import views

app_name = 'student_analyzer'

urlpatterns = [
    path('', views.student_list, name='list'),
    path('add/', views.add_student, name='add'),
]
