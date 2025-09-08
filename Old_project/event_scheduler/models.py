from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=255)
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        ordering = ['start_time']

    def __str__(self):
        return f"{self.title} ({self.start_time.strftime('%H:%M')} - {self.end_time.strftime('%H:%M')})"

    def conflicts_with(self, other_event):
        # Check for overlap: (start < other_end) AND (end > other_start)
        return self.start_time < other_event.end_time and self.end_time > other_event.start_time