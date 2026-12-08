from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ParkingZone, ParkingPassRequest
from .forms import ParkingPassRequestForm

def zone_list(request):
    zones = ParkingZone.objects.all().order_by('zone_code')
    return render(request, 'q18_parking_pass/list.html', {'zones': zones})

def zone_detail(request, pk):
    try:
        zone = get_object_or_404(ParkingZone, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Parking zone #{pk} not found."}, status=404)
    return render(request, 'q18_parking_pass/detail.html', {'zone': zone})

@login_required
def request_pass(request, pk=None):
    initial = {}
    if pk:
        initial['zone'] = get_object_or_404(ParkingZone, pk=pk)
    if request.method == 'POST':
        form = ParkingPassRequestForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.employee = request.user
            p.save()
            messages.success(request, f"Parking pass request for {p.vehicle_number} submitted to Security!")
            return redirect('q18_parking_pass:my_passes')
    else:
        form = ParkingPassRequestForm(initial=initial)
    return render(request, 'q18_parking_pass/form.html', {'form': form, 'title': 'Request Vehicle Parking Pass'})

@login_required
def my_passes(request):
    passes = ParkingPassRequest.objects.filter(employee=request.user).select_related('zone').order_by('-requested_at')
    return render(request, 'q18_parking_pass/history.html', {'passes': passes})

@login_required
def security_desk(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access limited to Security / Staff.")
    all_passes = ParkingPassRequest.objects.all().select_related('employee', 'zone').order_by('-requested_at')
    return render(request, 'q18_parking_pass/security.html', {'passes': all_passes})
