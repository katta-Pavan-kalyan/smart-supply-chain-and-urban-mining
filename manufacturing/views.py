
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError, DataError
from .models import Production


def production_list(request):
    productions = Production.objects.all().order_by('-created_at')

    context = {
        'productions': productions,
        'in_progress_count': Production.objects.filter(status='In Progress').count(),
        'completed_count': Production.objects.filter(status='Completed').count(),
        'planned_count': Production.objects.filter(status='Planned').count(),
    }

    return render(
        request,
        'manufacturing/production_list.html',
        context
    )


def add_production(request):
    if request.method == 'POST':
        try:
            Production.objects.create(
                product_name=request.POST.get('product_name', '').strip(),
                raw_material=request.POST.get('raw_material', '').strip(),
                required_quantity=request.POST.get('required_quantity'),
                production_quantity=request.POST.get('production_quantity'),
                start_date=request.POST.get('start_date'),
                expected_completion=request.POST.get('expected_completion'),
                status=request.POST.get('status') or 'Planned'
            )

            messages.success(request, 'Production record added successfully!')
            return redirect('production_list')

        except (ValueError, DataError, IntegrityError) as error:
            messages.error(request, f'Unable to save production record: {error}')

    return render(request, 'manufacturing/add_production.html')


def edit_production(request, id):
    record = get_object_or_404(Production, id=id)

    if request.method == 'POST':
        try:
            record.product_name = request.POST.get('product_name', '').strip()
            record.raw_material = request.POST.get('raw_material', '').strip()
            record.required_quantity = request.POST.get('required_quantity')
            record.production_quantity = request.POST.get('production_quantity')
            record.start_date = request.POST.get('start_date')
            record.expected_completion = request.POST.get('expected_completion')
            record.status = request.POST.get('status') or 'Planned'

            record.save()

            messages.success(request, 'Production record updated successfully!')
            return redirect('production_list')

        except (ValueError, DataError, IntegrityError) as error:
            messages.error(request, f'Unable to update production record: {error}')

    return render(
        request,
        'manufacturing/edit_production.html',
        {'record': record}
    )


def delete_production(request, id):
    record = get_object_or_404(Production, id=id)

    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Production record deleted successfully!')
        return redirect('production_list')

    return render(
        request,
        'manufacturing/delete_production.html',
        {'record': record}
    )
