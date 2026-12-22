
from django.shortcuts import render, redirect, get_object_or_404
from .models import EWasteCollection


def ewaste_list(request):
    records = EWasteCollection.objects.all().order_by('-created_at')

    return render(
        request,
        'urban_mining/ewaste_list.html',
        {'records': records}
    )


def add_ewaste(request):
    if request.method == 'POST':
        EWasteCollection.objects.create(
            source_name=request.POST.get('source_name'),
            waste_type=request.POST.get('waste_type'),
            quantity=request.POST.get('quantity'),
            collection_date=request.POST.get('collection_date'),
            location=request.POST.get('location'),
            recovered_material=request.POST.get('recovered_material'),
            recovered_quantity=request.POST.get('recovered_quantity') or 0,
            status=request.POST.get('status') or 'Collected'
        )

        return redirect('ewaste_list')

    return render(request, 'urban_mining/add_ewaste.html')


def edit_ewaste(request, id):
    record = get_object_or_404(EWasteCollection, id=id)

    if request.method == 'POST':
        record.source_name = request.POST.get('source_name')
        record.waste_type = request.POST.get('waste_type')
        record.quantity = request.POST.get('quantity')
        record.collection_date = request.POST.get('collection_date')
        record.location = request.POST.get('location')
        record.recovered_material = request.POST.get('recovered_material')
        record.recovered_quantity = request.POST.get('recovered_quantity') or 0
        record.status = request.POST.get('status')

        record.save()

        return redirect('ewaste_list')

    return render(
        request,
        'urban_mining/edit_ewaste.html',
        {'record': record}
    )

def delete_ewaste(request, id):
    record = get_object_or_404(EWasteCollection, id=id)

    if request.method == 'POST':
        record.delete()
        return redirect('ewaste_list')

    return render(
        request,
        'urban_mining/delete_ewaste.html',
        {'record': record}
    )



