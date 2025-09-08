from django.db import models
from apps.common.models import TimestampedModel


class Product(TimestampedModel):
    """Product inventory tracking with SKU-based identification."""
    sku = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=255)
    quantity = models.IntegerField(default=0)  # Renamed from qty for clarity
    
    def is_low_stock(self, threshold=5):
        """Check if product is below stock threshold."""
        return self.quantity < threshold
    
    def __str__(self):
        return f"{self.name} ({self.sku})"
