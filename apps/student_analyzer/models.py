from django.db import models
from django.db.models import JSONField
from apps.common.models import TimestampedModel
from edge.utils import calculate_grade_from_average


class Student(TimestampedModel):
    """Student model with grade calculation functionality."""
    student_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=255)
    scores = JSONField(default=list)  # List of numeric scores
    
    def compute_average(self):
        """Calculate average score from all scores."""
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)
    
    def get_grade(self):
        """Get letter grade based on average using shared utility."""
        return calculate_grade_from_average(self.compute_average())
    
    def __str__(self):
        return f"{self.name} ({self.student_id})"
