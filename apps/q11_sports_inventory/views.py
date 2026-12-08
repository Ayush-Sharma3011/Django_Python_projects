from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import SportsEquipment, MaintenanceCheck
from .forms import MaintenanceCheckForm

def equipment_list(request):
    items = SportsEquipment.objects.all().order_by('sport')
    return render(request, 'q11_sports_inventory/list.html', {'items': items})

def equipment_detail(request, pk):
    try:
        item = get_object_or_404(SportsEquipment, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Sports equipment #{pk} not found."}, status=404)
    checks = item.maintenance_checks.all().order_by('-check_date')
    return render(request, 'q11_sports_inventory/detail.html', {'item': item, 'checks': checks})

@login_required
def add_maintenance(request, pk=None):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff permission required to log maintenance.")
    initial = {}
    if pk:
        initial['equipment'] = get_object_or_404(SportsEquipment, pk=pk)
    if request.method == 'POST':
        form = MaintenanceCheckForm(request.POST)
        if form.is_valid():
            chk = form.save()
            messages.success(request, f"Maintenance check logged for {chk.equipment.name}!")
            return redirect('q11_sports_inventory:detail', pk=chk.equipment.pk)
    else:
        form = MaintenanceCheckForm(initial=initial)
    return render(request, 'q11_sports_inventory/form.html', {'form': form, 'title': 'Record Equipment Maintenance'})

@login_required
def maintenance_log(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    checks = MaintenanceCheck.objects.all().select_related('equipment').order_by('-check_date')
    return render(request, 'q11_sports_inventory/history.html', {'checks': checks})
