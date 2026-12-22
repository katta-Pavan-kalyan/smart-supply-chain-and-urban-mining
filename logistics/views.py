
from django.shortcuts import render, redirect, get_object_or_404
from .models import Shipment


def shipment_list(request):
    records = Shipment.objects.all().order_by('-created_at')

    return render(
        request,
        'logistics/shipment_list.html',
        {'records': records}
    )


def add_shipment(request):
    if request.method == 'POST':
        Shipment.objects.create(
            shipment_name=request.POST.get('shipment_name'),
            tracking_number=request.POST.get('tracking_number'),
            transport_mode=request.POST.get('transport_mode'),
            source=request.POST.get('source'),
            destination=request.POST.get('destination'),
            dispatch_date=request.POST.get('dispatch_date'),
            expected_delivery=request.POST.get('expected_delivery'),
            status=request.POST.get('status') or 'Pending'
        )

        return redirect('shipment_list')

    return render(request, 'logistics/add_shipment.html')


def edit_shipment(request, id):
    record = get_object_or_404(Shipment, id=id)

    if request.method == 'POST':
        record.shipment_name = request.POST.get('shipment_name')
        record.tracking_number = request.POST.get('tracking_number')
        record.transport_mode = request.POST.get('transport_mode')
        record.source = request.POST.get('source')
        record.destination = request.POST.get('destination')
        record.dispatch_date = request.POST.get('dispatch_date')
        record.expected_delivery = request.POST.get('expected_delivery')
        record.status = request.POST.get('status')

        record.save()

        return redirect('shipment_list')

    return render(
        request,
        'logistics/edit_shipment.html',
        {'record': record}
    )


def delete_shipment(request, id):
    record = get_object_or_404(Shipment, id=id)

    if request.method == 'POST':
        record.delete()
        return redirect('shipment_list')

    return render(
        request,
        'logistics/delete_shipment.html',
        {'record': record}
    )
