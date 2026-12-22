
from django.db import models


class Shipment(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Dispatched', 'Dispatched'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    shipment_name = models.CharField(max_length=150)
    tracking_number = models.CharField(max_length=100, unique=True)

    transport_mode = models.CharField(max_length=50)

    source = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)

    dispatch_date = models.DateField()
    expected_delivery = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tracking_number

