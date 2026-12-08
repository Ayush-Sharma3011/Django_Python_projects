from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import ProduceCategory, Produce, BuyerEnquiry
from .forms import BuyerEnquiryForm

def produce_list(request):
    # Session category memory
    session_cat = request.session.get('q14_produce_cat')
    cat_id = request.GET.get('cat', session_cat)

    items = Produce.objects.all().select_related('category')
    if cat_id:
        items = items.filter(category_id=cat_id)
        request.session['q14_produce_cat'] = cat_id

    categories = ProduceCategory.objects.all()
    return render(request, 'q14_produce_marketplace/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': str(cat_id) if cat_id else '',
    })

def produce_detail(request, pk):
    try:
        item = get_object_or_404(Produce, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Produce item #{pk} not found."}, status=404)
    return render(request, 'q14_produce_marketplace/detail.html', {'item': item})

@login_required
def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['produce'] = get_object_or_404(Produce, pk=pk)
    if request.method == 'POST':
        form = BuyerEnquiryForm(request.POST)
        if form.is_valid():
            enq = form.save(commit=False)
            enq.buyer = request.user
            enq.save()
            messages.success(request, f"Enquiry for {enq.quantity} {enq.produce.unit} of {enq.produce.name} placed!")
            return redirect('q14_produce_marketplace:my_enquiries')
    else:
        form = BuyerEnquiryForm(initial=initial)
    return render(request, 'q14_produce_marketplace/form.html', {'form': form, 'title': 'Place Produce Order / Enquiry'})

@login_required
def my_enquiries(request):
    enquiries = BuyerEnquiry.objects.filter(buyer=request.user).select_related('produce').order_by('-created_at')
    return render(request, 'q14_produce_marketplace/history.html', {'enquiries': enquiries})
