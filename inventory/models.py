
from django.db import models


class Inventory(models.Model):

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Low Stock', 'Low Stock'),
        ('Out of Stock', 'Out of Stock'),
    ]

    item_name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    quantity = models.FloatField(default=0)
    unit = models.CharField(max_length=30)
    warehouse = models.CharField(max_length=150)

    minimum_stock = models.FloatField(default=10)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        self.quantity = float(self.quantity)
        self.minimum_stock = float(self.minimum_stock)

        if self.quantity <= 0:
            self.status = 'Out of Stock'

        elif self.quantity <= self.minimum_stock:
            self.status = 'Low Stock'

        else:
            self.status = 'Available'

        super().save(*args, **kwargs)

    def __str__(self):
        return self.item_name

