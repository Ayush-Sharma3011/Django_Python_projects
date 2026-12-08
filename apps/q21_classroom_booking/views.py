from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Classroom, RoomBooking
from .forms import RoomBookingForm

def classroom_list(request):
    rooms = Classroom.objects.filter(is_active=True).order_by('room_number')
    return render(request, 'q21_classroom_booking/list.html', {'rooms': rooms})

def classroom_detail(request, pk):
    try:
        room = get_object_or_404(Classroom, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Classroom #{pk} was not found."}, status=404)
    return render(request, 'q21_classroom_booking/detail.html', {'room': room})

@login_required
def book_room(request, pk=None):
    initial = {}
    if pk:
        initial['classroom'] = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        form = RoomBookingForm(request.POST)
        if form.is_valid():
            b = form.save(commit=False)
            b.user = request.user
            b.save()
            messages.success(request, f"Classroom request for {b.classroom.room_number} submitted!")
            return redirect('q21_classroom_booking:my_bookings')
    else:
        form = RoomBookingForm(initial=initial)
    return render(request, 'q21_classroom_booking/form.html', {'form': form, 'title': 'Request Study Room Booking'})

@login_required
def my_bookings(request):
    bookings = RoomBooking.objects.filter(user=request.user).select_related('classroom').order_by('-booking_date')
    return render(request, 'q21_classroom_booking/history.html', {'bookings': bookings})
