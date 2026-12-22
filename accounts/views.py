

from django.shortcuts import render, redirect
from .models import Supplier


def supplier_list(request):
    suppliers = Supplier.objects.all().order_by('-created_at')
    return render(
        request,
        'suppliers/supplier_list.html',
        {'suppliers': suppliers}
    )


def add_supplier(request):
    if request.method == 'POST':
        Supplier.objects.create(
            name=request.POST.get('name'),
            contact_person=request.POST.get('contact_person'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            category=request.POST.get('category'),
            rating=request.POST.get('rating') or 0,
            status=request.POST.get('status') or 'Pending'
        )
        return redirect('supplier_list')

    return render(request, 'suppliers/add_supplier.html')
def delete_supplier(request, id):
    supplier = Supplier.objects.get(id=id)

    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')

    return render(
        request,
        'suppliers/delete_supplier.html',
        {'supplier': supplier}
    )

