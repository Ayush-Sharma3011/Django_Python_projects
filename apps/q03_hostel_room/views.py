from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import RoomType, RoomRequest
from .forms import RoomRequestForm

def room_type_list(request):
    rooms = RoomType.objects.all()
    return render(request, 'q03_hostel_room/list.html', {'rooms': rooms})

def room_type_detail(request, pk):
    try:
        room = get_object_or_404(RoomType, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Room Type #{pk} does not exist in the hostel inventory."}, status=404)
    return render(request, 'q03_hostel_room/detail.html', {'room': room})

@login_required
def submit_request(request, room_pk=None):
    initial = {}
    if room_pk:
        initial['room_type'] = get_object_or_404(RoomType, pk=room_pk)
    if request.method == 'POST':
        form = RoomRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.student = request.user
            req.save()
            messages.success(request, f"Accommodation request for {req.room_type.name} submitted successfully!")
            return redirect('q03_hostel_room:my_requests')
        else:
            messages.error(request, "Validation error: Check form fields.")
    else:
        form = RoomRequestForm(initial=initial)
    return render(request, 'q03_hostel_room/form.html', {'form': form, 'title': 'Hostel Room Booking Request'})

@login_required
def my_requests(request):
    requests = RoomRequest.objects.filter(student=request.user).select_related('room_type').order_by('-request_date')
    return render(request, 'q03_hostel_room/history.html', {'requests': requests})

@login_required
def warden_dashboard(request):
    # Warden group permission workflow
    is_warden = request.user.groups.filter(name='Warden').exists() or request.user.is_staff or request.user.is_superuser
    if not is_warden:
        return HttpResponseForbidden("Access Denied: Only users in the 'Warden' group can review hostel requests.")
    all_requests = RoomRequest.objects.all().select_related('student', 'room_type').order_by('-request_date')
    return render(request, 'q03_hostel_room/warden.html', {'requests': all_requests})

@login_required
def update_status(request, pk, new_status):
    is_warden = request.user.groups.filter(name='Warden').exists() or request.user.is_staff
    if not is_warden:
        return HttpResponseForbidden("Unauthorized.")
    req = get_object_or_404(RoomRequest, pk=pk)
    if new_status in ['Approved', 'Rejected', 'Pending']:
        req.status = new_status
        req.save()
        messages.info(request, f"Request #{pk} marked as {new_status}.")
    return redirect('q03_hostel_room:warden_dashboard')
