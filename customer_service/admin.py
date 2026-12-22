
from django.contrib import admin
from .models import CustomerRequest


@admin.register(CustomerRequest)
class CustomerRequestAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'email',
        'phone',
        'request_type',
        'subject',
        'priority',
        'status',
        'created_at',
    )

    search_fields = (
        'customer_name',
        'email',
        'subject',
    )

    list_filter = (
        'request_type',
        'priority',
        'status',
    )

