from django.db import models
from django.db.models import JSONField

class Student(models.Model):
    student_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=255)
    scores = JSONField(default=list)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

    def compute_average(self):
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)

    def get_grade(self):
        average = self.compute_average()
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'
