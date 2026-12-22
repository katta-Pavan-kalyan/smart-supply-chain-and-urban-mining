
from django.contrib import admin
from .models import Supplier


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'contact_person',
        'email',
        'phone',
        'category',
        'rating',
        'status',
    )

    search_fields = ('name', 'email', 'category')

    list_filter = ('status', 'category')

