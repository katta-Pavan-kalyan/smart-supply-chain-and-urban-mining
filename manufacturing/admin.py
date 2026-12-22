
from django.contrib import admin
from .models import Production


@admin.register(Production)
class ProductionAdmin(admin.ModelAdmin):

    list_display = (
        'product_name',
        'raw_material',
        'required_quantity',
        'production_quantity',
        'start_date',
        'expected_completion',
        'status',
    )

    search_fields = ('product_name', 'raw_material')

    list_filter = ('status', 'start_date')

