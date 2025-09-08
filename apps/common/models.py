"""
Common models used across multiple apps.

Base classes and shared model mixins to reduce code duplication.
"""
from django.db import models


class TimestampedModel(models.Model):
    """
    Abstract base class that provides self-updating 'created' and 'modified' fields.
    
    Extracted from repetitive timestamp patterns in original apps.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True
