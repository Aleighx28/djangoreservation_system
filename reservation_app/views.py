from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse

from .models import (
    Customer,
    TableCategory,
    Table,
    ReservationStatus,
    Reservation,
    Payment,
    AuditLog,
)

from .forms import (
    CustomerForm,
    TableCategoryForm,
    TableForm,
    ReservationStatusForm,
    ReservationForm,
    PaymentForm,
)




def customer_list(request):
    customers = Customer.objects.all()
    return JsonResponse({
        'customers': list(
            customers.values()
        )
    })


def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    return JsonResponse({
        'id': customer.pk,
        'data': str(customer),
    })


def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('reservation_app:customer_list')
    else:
        form = CustomerForm()

    return JsonResponse({
        'message': 'Customer form ready',
        'fields': list(form.fields.keys()),
    })


def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect('reservation_app:customer_detail', pk=pk)
    else:
        form = CustomerForm(instance=customer)

    return JsonResponse({
        'message': 'Customer update form ready',
        'id': customer.pk,
    })


def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)

    if request.method == 'POST':
        customer.delete()
        return redirect('reservation_app:customer_list')

    return JsonResponse({
        'message': 'POST request required to delete customer',
        'id': customer.pk,
    })




def table_category_list(request):
    categories = TableCategory.objects.all()

    return JsonResponse({
        'table_categories': list(
            categories.values()
        )
    })


def table_category_detail(request, pk):
    category = get_object_or_404(
        TableCategory,
        pk=pk
    )

    return JsonResponse({
        'id': category.pk,
        'data': str(category),
    })


def table_category_create(request):
    if request.method == 'POST':
        form = TableCategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:table_category_list'
            )
    else:
        form = TableCategoryForm()

    return JsonResponse({
        'message': 'Table category form ready',
        'fields': list(form.fields.keys()),
    })


def table_category_update(request, pk):
    category = get_object_or_404(
        TableCategory,
        pk=pk
    )

    if request.method == 'POST':
        form = TableCategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:table_category_detail',
                pk=pk
            )
    else:
        form = TableCategoryForm(
            instance=category
        )

    return JsonResponse({
        'message': 'Table category update form ready',
        'id': category.pk,
    })


def table_category_delete(request, pk):
    category = get_object_or_404(
        TableCategory,
        pk=pk
    )

    if request.method == 'POST':
        category.delete()
        return redirect(
            'reservation_app:table_category_list'
        )

    return JsonResponse({
        'message': 'POST request required to delete category',
        'id': category.pk,
    })




def table_list(request):
    tables = Table.objects.all()

    return JsonResponse({
        'tables': list(
            tables.values()
        )
    })


def table_detail(request, pk):
    table = get_object_or_404(
        Table,
        pk=pk
    )

    return JsonResponse({
        'id': table.pk,
        'data': str(table),
    })


def table_create(request):
    if request.method == 'POST':
        form = TableForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:table_list'
            )
    else:
        form = TableForm()

    return JsonResponse({
        'message': 'Table form ready',
        'fields': list(form.fields.keys()),
    })


def table_update(request, pk):
    table = get_object_or_404(
        Table,
        pk=pk
    )

    if request.method == 'POST':
        form = TableForm(
            request.POST,
            instance=table
        )

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:table_detail',
                pk=pk
            )
    else:
        form = TableForm(instance=table)

    return JsonResponse({
        'message': 'Table update form ready',
        'id': table.pk,
    })


def table_delete(request, pk):
    table = get_object_or_404(
        Table,
        pk=pk
    )

    if request.method == 'POST':
        table.delete()
        return redirect(
            'reservation_app:table_list'
        )

    return JsonResponse({
        'message': 'POST request required to delete table',
        'id': table.pk,
    })


# =========================
# RESERVATION STATUS VIEWS
# =========================

def reservation_status_list(request):
    statuses = ReservationStatus.objects.all()

    return JsonResponse({
        'reservation_statuses': list(
            statuses.values()
        )
    })


def reservation_status_create(request):
    if request.method == 'POST':
        form = ReservationStatusForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:reservation_status_list'
            )
    else:
        form = ReservationStatusForm()

    return JsonResponse({
        'message': 'Reservation status form ready',
        'fields': list(form.fields.keys()),
    })


def reservation_status_update(request, pk):
    status = get_object_or_404(
        ReservationStatus,
        pk=pk
    )

    if request.method == 'POST':
        form = ReservationStatusForm(
            request.POST,
            instance=status
        )

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:reservation_status_list'
            )
    else:
        form = ReservationStatusForm(
            instance=status
        )

    return JsonResponse({
        'message': 'Reservation status update form ready',
        'id': status.pk,
    })


def reservation_status_delete(request, pk):
    status = get_object_or_404(
        ReservationStatus,
        pk=pk
    )

    if request.method == 'POST':
        status.delete()
        return redirect(
            'reservation_app:reservation_status_list'
        )

    return JsonResponse({
        'message': 'POST request required to delete status',
        'id': status.pk,
    })


# =========================
# RESERVATION VIEWS
# =========================

def reservation_list(request):
    reservations = Reservation.objects.all()

    customer_id = request.GET.get('customer')
    reservation_date = request.GET.get(
        'reservation_date'
    )

    if customer_id:
        reservations = reservations.filter(
            customer_id=customer_id
        )

    if reservation_date:
        reservations = reservations.filter(
            reservation_date=reservation_date
        )

    return JsonResponse({
        'reservations': list(
            reservations.values()
        )
    })


def reservation_detail(request, pk):
    reservation = get_object_or_404(
        Reservation,
        pk=pk
    )

    return JsonResponse({
        'id': reservation.pk,
        'data': str(reservation),
    })


def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)

        if form.is_valid():
            reservation = form.save()

            AuditLog.objects.create(
                reservation=reservation,
                action='Created reservation',
            )

            return redirect(
                'reservation_app:reservation_detail',
                pk=reservation.pk
            )
    else:
        form = ReservationForm()

    return JsonResponse({
        'message': 'Reservation form ready',
        'fields': list(form.fields.keys()),
        'errors': form.errors,
    })


def reservation_update(request, pk):
    reservation = get_object_or_404(
        Reservation,
        pk=pk
    )

    if request.method == 'POST':
        form = ReservationForm(
            request.POST,
            instance=reservation
        )

        if form.is_valid():
            reservation = form.save()

            AuditLog.objects.create(
                reservation=reservation,
                action='Updated reservation',
            )

            return redirect(
                'reservation_app:reservation_detail',
                pk=pk
            )
    else:
        form = ReservationForm(
            instance=reservation
        )

    return JsonResponse({
        'message': 'Reservation update form ready',
        'id': reservation.pk,
        'errors': form.errors,
    })


def reservation_cancel(request, pk):
    reservation = get_object_or_404(
        Reservation,
        pk=pk
    )

    if request.method == 'POST':
        reservation.status = (
            ReservationStatus.objects.filter(
                name__iexact='Cancelled'
            ).first()
        )

        reservation.save()

        AuditLog.objects.create(
            reservation=reservation,
            action='Cancelled reservation',
        )

        return redirect(
            'reservation_app:reservation_detail',
            pk=pk
        )

    return JsonResponse({
        'message': 'POST request required to cancel reservation',
        'id': reservation.pk,
    })




def payment_list(request):
    payments = Payment.objects.all()

    reservation_id = request.GET.get(
        'reservation'
    )

    if reservation_id:
        payments = payments.filter(
            reservation_id=reservation_id
        )

    return JsonResponse({
        'payments': list(
            payments.values()
        )
    })


def payment_detail(request, pk):
    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    return JsonResponse({
        'id': payment.pk,
        'data': str(payment),
    })


def payment_create(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:payment_list'
            )
    else:
        form = PaymentForm()

    return JsonResponse({
        'message': 'Payment form ready',
        'fields': list(form.fields.keys()),
    })


def payment_update(request, pk):
    payment = get_object_or_404(
        Payment,
        pk=pk
    )

    if request.method == 'POST':
        form = PaymentForm(
            request.POST,
            instance=payment
        )

        if form.is_valid():
            form.save()
            return redirect(
                'reservation_app:payment_detail',
                pk=pk
            )
    else:
        form = PaymentForm(
            instance=payment
        )

    return JsonResponse({
        'message': 'Payment update form ready',
        'id': payment.pk,
    })




def audit_log_list(request):
    logs = AuditLog.objects.all()

    reservation_id = request.GET.get(
        'reservation'
    )

    if reservation_id:
        logs = logs.filter(
            reservation_id=reservation_id
        )

    return JsonResponse({
        'audit_logs': list(
            logs.values()
        )
    })


def audit_log_detail(request, pk):
    log = get_object_or_404(
        AuditLog,
        pk=pk
    )

    return JsonResponse({
        'id': log.pk,
        'data': str(log),
    })