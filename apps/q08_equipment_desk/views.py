from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Equipment, BorrowRequest
from .forms import BorrowRequestForm

def equipment_list(request):
    items = Equipment.objects.all().order_by('name')
    return render(request, 'q08_equipment_desk/list.html', {'items': items})

def equipment_detail(request, pk):
    try:
        item = get_object_or_404(Equipment, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Equipment #{pk} not found in lab records."}, status=404)
    return render(request, 'q08_equipment_desk/detail.html', {'item': item})

@login_required
def request_borrow(request, pk=None):
    initial = {}
    if pk:
        initial['equipment'] = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        form = BorrowRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            messages.success(request, f"Borrow request for '{req.equipment.name}' submitted to Lab Staff!")
            return redirect('q08_equipment_desk:my_history')
    else:
        form = BorrowRequestForm(initial=initial)
    return render(request, 'q08_equipment_desk/form.html', {'form': form, 'title': 'Request Media Equipment'})

@login_required
def my_history(request):
    requests = BorrowRequest.objects.filter(user=request.user).select_related('equipment').order_by('-requested_at')
    return render(request, 'q08_equipment_desk/history.html', {'requests': requests})

@login_required
def lab_staff_desk(request):
    if not (request.user.groups.filter(name='LabStaff').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access restricted to Lab Staff group.")
    all_requests = BorrowRequest.objects.all().select_related('user', 'equipment').order_by('-requested_at')
    return render(request, 'q08_equipment_desk/staff.html', {'requests': all_requests})

@login_required
def update_status(request, pk, status):
    if not (request.user.groups.filter(name='LabStaff').exists() or request.user.is_staff):
        return HttpResponseForbidden("Lab staff permission required.")
    req = get_object_or_404(BorrowRequest, pk=pk)
    req.status = status
    req.save()
    messages.info(request, f"Request #{pk} updated to {status}.")
    return redirect('q08_equipment_desk:staff')
