from django.contrib import admin
from .models import EWasteCollection


@admin.register(EWasteCollection)
class EWasteCollectionAdmin(admin.ModelAdmin):

    list_display = (
        'source_name',
        'waste_type',
        'quantity',
        'recovered_material',
        'recovered_quantity',
        'status',
        'collection_date',
    )

    search_fields = ('source_name', 'waste_type', 'location')

    list_filter = ('status', 'waste_type')
