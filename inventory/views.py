
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Inventory


def inventory_list(request):
    records = list(Inventory.objects.all().order_by('-updated_at'))

    available_count = sum(
        1 for item in records if item.status == 'Available'
    )
    low_stock_count = sum(
        1 for item in records if item.status == 'Low Stock'
    )
    out_of_stock_count = sum(
        1 for item in records if item.status == 'Out of Stock'
    )

    context = {
        'records': records,
        'available_count': available_count,
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count,
    }

    return render(request, 'inventory/inventory_list.html', context)


def add_inventory(request):
    if request.method == 'POST':
        try:
            Inventory.objects.create(
                item_name=request.POST.get('item_name', '').strip(),
                category=request.POST.get('category', '').strip(),
                quantity=float(request.POST.get('quantity')),
                unit=request.POST.get('unit', '').strip(),
                warehouse=request.POST.get('warehouse', '').strip(),
                minimum_stock=float(request.POST.get('minimum_stock') or 10)
            )
            messages.success(request, 'Inventory added successfully!')
            return redirect('inventory_list')
        except (ValueError, TypeError):
            messages.error(request, 'Please enter valid inventory details.')

    return render(request, 'inventory/add_inventory.html')


def edit_inventory(request, id):
    record = get_object_or_404(Inventory, id=id)

    if request.method == 'POST':
        try:
            record.item_name = request.POST.get('item_name', '').strip()
            record.category = request.POST.get('category', '').strip()
            record.quantity = float(request.POST.get('quantity'))
            record.unit = request.POST.get('unit', '').strip()
            record.warehouse = request.POST.get('warehouse', '').strip()
            record.minimum_stock = float(request.POST.get('minimum_stock') or 10)
            record.save()

            messages.success(request, 'Inventory updated successfully!')
            return redirect('inventory_list')
        except (ValueError, TypeError):
            messages.error(request, 'Please enter valid inventory details.')

    return render(
        request,
        'inventory/edit_inventory.html',
        {'record': record, 'item': record}
    )


def delete_inventory(request, id):
    record = get_object_or_404(Inventory, id=id)

    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Inventory deleted successfully!')
        return redirect('inventory_list')

    return render(
        request,
        'inventory/delete_inventory.html',
        {'record': record, 'item': record}
    )

