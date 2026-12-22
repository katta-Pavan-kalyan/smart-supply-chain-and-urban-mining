
from django.db import models


class Procurement(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Ordered', 'Ordered'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    item_name = models.CharField(max_length=150)
    supplier_name = models.CharField(max_length=150)
    quantity = models.FloatField()
    unit_price = models.FloatField()
    total_amount = models.FloatField(default=0)
    order_date = models.DateField()
    expected_delivery = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_amount = float(self.quantity) * float(self.unit_price)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.item_name

