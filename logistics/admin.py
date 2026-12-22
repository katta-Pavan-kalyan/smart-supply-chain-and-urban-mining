
from django.contrib import admin
from .models import Shipment


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):

    list_display = (
        'shipment_name',
        'tracking_number',
        'transport_mode',
        'source',
        'destination',
        'dispatch_date',
        'expected_delivery',
        'status',
    )

    search_fields = (
        'shipment_name',
        'tracking_number',
        'source',
        'destination',
    )

    list_filter = ('status', 'transport_mode')


