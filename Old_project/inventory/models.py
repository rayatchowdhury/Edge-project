from django.db import models

class Product(models.Model):
    sku = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=255)
    qty = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.sku})"