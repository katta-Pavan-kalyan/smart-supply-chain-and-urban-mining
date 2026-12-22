
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum, Q
from .models import Procurement


def procurement_list(request):

    # Get all purchase orders
    records = Procurement.objects.all().order_by('-created_at')

    # Search functionality
    search_query = request.GET.get('search', '').strip()

    if search_query:
        records = records.filter(
            Q(item_name__icontains=search_query) |
            Q(supplier_name__icontains=search_query)
        )

    # Status filter
    selected_status = request.GET.get('status', '')

    if selected_status:
        records = records.filter(status=selected_status)

    # Live database statistics
    total_orders = Procurement.objects.count()

    pending_count = Procurement.objects.filter(
        status='Pending'
    ).count()

    ordered_count = Procurement.objects.filter(
        status='Ordered'
    ).count()

    delivered_count = Procurement.objects.filter(
        status='Delivered'
    ).count()

    # Total purchase value
    total_purchase_value = Procurement.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    context = {
        'records': records,
        'total_orders': total_orders,
        'pending_count': pending_count,
        'ordered_count': ordered_count,
        'delivered_count': delivered_count,
        'total_purchase_value': total_purchase_value,
        'search_query': search_query,
        'selected_status': selected_status,
    }

    return render(
        request,
        'procurement/procurement_list.html',
        context
    )


def add_procurement(request):

    if request.method == 'POST':

        Procurement.objects.create(
            item_name=request.POST.get('item_name'),
            supplier_name=request.POST.get('supplier_name'),
            quantity=request.POST.get('quantity'),
            unit_price=request.POST.get('unit_price'),
            order_date=request.POST.get('order_date'),
            expected_delivery=request.POST.get('expected_delivery'),
            status=request.POST.get('status') or 'Pending'
        )

        return redirect('procurement_list')

    return render(
        request,
        'procurement/add_procurement.html'
    )


def edit_procurement(request, id):

    record = get_object_or_404(Procurement, id=id)

    if request.method == 'POST':

        record.item_name = request.POST.get('item_name')
        record.supplier_name = request.POST.get('supplier_name')
        record.quantity = request.POST.get('quantity')
        record.unit_price = request.POST.get('unit_price')
        record.order_date = request.POST.get('order_date')
        record.expected_delivery = request.POST.get('expected_delivery')
        record.status = request.POST.get('status')

        record.save()

        return redirect('procurement_list')

    return render(
        request,
        'procurement/edit_procurement.html',
        {'record': record}
    )


def delete_procurement(request, id):

    record = get_object_or_404(Procurement, id=id)

    if request.method == 'POST':
        record.delete()
        return redirect('procurement_list')

    return render(
        request,
        'procurement/delete_procurement.html',
        {'record': record}
    )
