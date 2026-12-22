
from django.shortcuts import render, redirect, get_object_or_404
from .models import CustomerRequest


def customer_request_list(request):
    records = CustomerRequest.objects.all().order_by('-created_at')

    return render(
        request,
        'customer_service/customer_request_list.html',
        {'records': records}
    )


def add_customer_request(request):
    if request.method == 'POST':
        CustomerRequest.objects.create(
            customer_name=request.POST.get('customer_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            request_type=request.POST.get('request_type'),
            subject=request.POST.get('subject'),
            description=request.POST.get('description'),
            priority=request.POST.get('priority'),
            status=request.POST.get('status') or 'Open'
        )

        return redirect('customer_request_list')

    return render(
        request,
        'customer_service/add_customer_request.html'
    )


def edit_customer_request(request, id):
    record = get_object_or_404(CustomerRequest, id=id)

    if request.method == 'POST':
        record.customer_name = request.POST.get('customer_name')
        record.email = request.POST.get('email')
        record.phone = request.POST.get('phone')
        record.request_type = request.POST.get('request_type')
        record.subject = request.POST.get('subject')
        record.description = request.POST.get('description')
        record.priority = request.POST.get('priority')
        record.status = request.POST.get('status')

        record.save()

        return redirect('customer_request_list')

    return render(
        request,
        'customer_service/edit_customer_request.html',
        {'record': record}
    )


def delete_customer_request(request, id):
    record = get_object_or_404(CustomerRequest, id=id)

    if request.method == 'POST':
        record.delete()
        return redirect('customer_request_list')

    return render(
        request,
        'customer_service/delete_customer_request.html',
        {'record': record}
    )

