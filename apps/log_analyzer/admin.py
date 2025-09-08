from django.contrib import admin
from .models import LogFile

@admin.register(LogFile)
class LogFileAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
