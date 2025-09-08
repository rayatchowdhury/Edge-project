from django.db import models
from apps.common.models import TimestampedModel

class SensorReading(TimestampedModel):
    """Temperature sensor reading model."""
    sensor_id = models.CharField(max_length=100)
    temperature = models.FloatField()
    
    def __str__(self):
        return f"Sensor {self.sensor_id}: {self.temperature}°C"
