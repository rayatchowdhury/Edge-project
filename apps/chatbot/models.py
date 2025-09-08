from django.db import models
from apps.common.models import TimestampedModel

class Coupon(TimestampedModel):
    """Coupon model for discount codes."""
    code = models.CharField(max_length=50, unique=True)
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.code} ({self.discount_percent}%)"
