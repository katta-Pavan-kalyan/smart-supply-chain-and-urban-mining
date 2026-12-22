
from django.db import models


class Production(models.Model):

    STATUS_CHOICES = [
        ('Planned', 'Planned'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('On Hold', 'On Hold'),
        ('Cancelled', 'Cancelled'),
    ]

    product_name = models.CharField(max_length=150)
    raw_material = models.CharField(max_length=150)
    required_quantity = models.FloatField()
    production_quantity = models.FloatField()
    start_date = models.DateField()
    expected_completion = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Planned'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name
