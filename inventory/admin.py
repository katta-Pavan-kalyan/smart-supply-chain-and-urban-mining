
from django.contrib import admin
from .models import Inventory


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):

    list_display = (
        'item_name',
        'category',
        'quantity',
        'unit',
        'warehouse',
        'minimum_stock',
        'status',
    )

    search_fields = ('item_name', 'category', 'warehouse')

    list_filter = ('status', 'category', 'warehouse')

