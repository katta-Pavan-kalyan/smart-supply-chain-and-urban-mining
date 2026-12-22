
from django.contrib import admin
from .models import Procurement


@admin.register(Procurement)
class ProcurementAdmin(admin.ModelAdmin):

    list_display = (
        'item_name',
        'supplier_name',
        'quantity',
        'unit_price',
        'total_amount',
        'order_date',
        'expected_delivery',
        'status',
    )

    search_fields = ('item_name', 'supplier_name')

    list_filter = ('status', 'order_date')

