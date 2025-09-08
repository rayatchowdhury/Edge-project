from django.db import models
from apps.common.models import TimestampedModel

class LogFile(TimestampedModel):
    """Log file model for upload and analysis."""
    file = models.FileField(upload_to='logs/')
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
