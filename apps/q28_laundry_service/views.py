from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import LaundryService, LaundryOrder
from .forms import LaundryOrderForm

def service_list(request):
    services = LaundryService.objects.all().order_by('price_per_kg')
    return render(request, 'q28_laundry_service/list.html', {'services': services})

def service_detail(request, pk):
    try:
        service = get_object_or_404(LaundryService, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Laundry service #{pk} not found."}, status=404)
    return render(request, 'q28_laundry_service/detail.html', {'service': service})

@login_required
def place_order(request, pk=None):
    initial = {}
    if pk:
        initial['service'] = get_object_or_404(LaundryService, pk=pk)
    if request.method == 'POST':
        form = LaundryOrderForm(request.POST)
        if form.is_valid():
            o = form.save(commit=False)
            o.user = request.user
            o.save()
            messages.success(request, f"Laundry order #{o.id} placed successfully!")
            return redirect('q28_laundry_service:my_orders')
    else:
        form = LaundryOrderForm(initial=initial)
    return render(request, 'q28_laundry_service/form.html', {'form': form, 'title': 'Place Laundry Pickup Order'})

@login_required
def my_orders(request):
    orders = LaundryOrder.objects.filter(user=request.user).select_related('service').order_by('-order_date')
    return render(request, 'q28_laundry_service/history.html', {'orders': orders})

@login_required
def staff_orders(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    all_orders = LaundryOrder.objects.all().select_related('user', 'service').order_by('-order_date')
    return render(request, 'q28_laundry_service/staff.html', {'orders': all_orders})
