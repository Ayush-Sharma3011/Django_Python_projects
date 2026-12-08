from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import CollectionSchedule, PickupRequest
from .forms import PickupRequestForm

def schedule_list(request):
    schedules = CollectionSchedule.objects.all().order_by('area_name')
    return render(request, 'q22_recycling_request/list.html', {'schedules': schedules})

def schedule_detail(request, pk):
    try:
        schedule = get_object_or_404(CollectionSchedule, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Schedule #{pk} not found."}, status=404)
    return render(request, 'q22_recycling_request/detail.html', {'schedule': schedule})

@login_required
def request_pickup(request, pk=None):
    initial = {}
    if pk:
        initial['schedule'] = get_object_or_404(CollectionSchedule, pk=pk)
    if request.method == 'POST':
        form = PickupRequestForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.resident = request.user
            p.save()
            messages.success(request, f"Pickup request for {p.requested_date} scheduled!")
            return redirect('q22_recycling_request:my_requests')
    else:
        form = PickupRequestForm(initial=initial)
    return render(request, 'q22_recycling_request/form.html', {'form': form, 'title': 'Request Recycling Pickup'})

@login_required
def my_requests(request):
    # Residents see only their own requests
    requests = PickupRequest.objects.filter(resident=request.user).select_related('schedule').order_by('-requested_date')
    return render(request, 'q22_recycling_request/history.html', {'requests': requests})
