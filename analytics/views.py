
from django.shortcuts import render
from suppliers.models import Supplier
from urban_mining.models import EWasteCollection
from procurement.models import Procurement
from inventory.models import Inventory
from logistics.models import Shipment
from manufacturing.models import Production
from customer_service.models import CustomerRequest


def dashboard(request):

    total_suppliers = Supplier.objects.count()

    total_ewaste = sum(
        EWasteCollection.objects.values_list('quantity', flat=True)
    )

    total_recovered = sum(
        EWasteCollection.objects.values_list('recovered_quantity', flat=True)
    )

    total_orders = Procurement.objects.count()
    total_inventory = Inventory.objects.count()
    total_shipments = Shipment.objects.count()
    total_production = Production.objects.count()
    total_customer_requests = CustomerRequest.objects.count()

    # Supplier performance chart data
    supplier_chart_data = list(
        Supplier.objects.order_by('name').values('name', 'rating')
    )

    context = {
        'total_suppliers': total_suppliers,
        'total_ewaste': total_ewaste,
        'total_recovered': total_recovered,
        'total_orders': total_orders,
        'total_inventory': total_inventory,
        'total_shipments': total_shipments,
        'total_production': total_production,
        'total_customer_requests': total_customer_requests,
        'supplier_chart_data': supplier_chart_data,
    }

    return render(
        request,
        'analytics/dashboard.html',
        context
    )


