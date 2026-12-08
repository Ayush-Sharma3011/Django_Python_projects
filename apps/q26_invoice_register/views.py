from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Customer, Invoice, Payment
from .forms import PaymentEntryForm

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().select_related('customer').order_by('-issue_date')
    return render(request, 'q26_invoice_register/list.html', {'invoices': invoices})

@login_required
def invoice_detail(request, pk):
    try:
        invoice = get_object_or_404(Invoice, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Invoice #{pk} was not found."}, status=404)
    payments = invoice.payments.all().order_by('-payment_date')
    return render(request, 'q26_invoice_register/detail.html', {'invoice': invoice, 'payments': payments})

@login_required
def record_payment(request, pk=None):
    # Finance staff group check
    if not (request.user.groups.filter(name='Finance').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Finance staff group.")
    initial = {}
    if pk:
        initial['invoice'] = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form = PaymentEntryForm(request.POST)
        if form.is_valid():
            p = form.save()
            inv = p.invoice
            if inv.balance_due <= 0:
                inv.is_paid = True
                inv.save()
            messages.success(request, f"Payment of Rs. {p.payment_amount} recorded for {inv.invoice_number}!")
            return redirect('q26_invoice_register:detail', pk=inv.pk)
    else:
        form = PaymentEntryForm(initial=initial)
    return render(request, 'q26_invoice_register/form.html', {'form': form, 'title': 'Record Invoice Payment'})
