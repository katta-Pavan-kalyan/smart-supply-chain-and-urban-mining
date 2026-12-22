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
def edit_supplier(request, id):
    supplier = Supplier.objects.get(id=id)

    if request.method == 'POST':
        supplier.name = request.POST.get('name')
        supplier.contact_person = request.POST.get('contact_person')
        supplier.email = request.POST.get('email')
        supplier.phone = request.POST.get('phone')
        supplier.address = request.POST.get('address')
        supplier.category = request.POST.get('category')
        supplier.rating = request.POST.get('rating') or 0
        supplier.status = request.POST.get('status')

        supplier.save()

        return redirect('supplier_list')

    return render(
        request,
        'suppliers/edit_supplier.html',
        {'supplier': supplier}
    )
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