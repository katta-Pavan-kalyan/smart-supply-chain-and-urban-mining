from django.db import models


class EWasteCollection(models.Model):

    STATUS_CHOICES = [
        ('Collected', 'Collected'),
        ('Sorting', 'Sorting'),
        ('Processed', 'Processed'),
    ]

    source_name = models.CharField(max_length=150)
    waste_type = models.CharField(max_length=100)
    quantity = models.FloatField()
    collection_date = models.DateField()
    location = models.CharField(max_length=200)

    recovered_material = models.CharField(
        max_length=150,
        blank=True
    )

    recovered_quantity = models.FloatField(default=0)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Collected'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.source_name
