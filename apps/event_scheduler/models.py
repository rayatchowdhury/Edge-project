from django.db import models
from apps.common.models import TimestampedModel
from edge.utils import is_time_overlap


class Event(TimestampedModel):
    """Event model with conflict detection."""
    title = models.CharField(max_length=255)
    start_time = models.TimeField()
    end_time = models.TimeField()
    
    def conflicts_with(self, other_event):
        """Check if this event conflicts with another using shared utility."""
        return is_time_overlap(
            self.start_time, self.end_time,
            other_event.start_time, other_event.end_time
        )
    
    def __str__(self):
        return f"{self.title} ({self.start_time} - {self.end_time})"
