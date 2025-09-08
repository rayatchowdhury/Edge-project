from django.db import models

class LogFile(models.Model):
    file = models.FileField(upload_to='log_files/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name