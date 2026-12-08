from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import MentorProfile, MentorAppointment
from .forms import MentorAppointmentForm

def mentor_list(request):
    mentors = MentorProfile.objects.all().select_related('user')
    return render(request, 'q29_mentor_portal/list.html', {'mentors': mentors})

def mentor_detail(request, pk):
    try:
        mentor = get_object_or_404(MentorProfile, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Mentor #{pk} not found."}, status=404)
    return render(request, 'q29_mentor_portal/detail.html', {'mentor': mentor})

@login_required
def book_appointment(request, pk=None):
    initial = {}
    if pk:
        initial['mentor'] = get_object_or_404(MentorProfile, pk=pk)
    if request.method == 'POST':
        form = MentorAppointmentForm(request.POST)
        if form.is_valid():
            apt = form.save(commit=False)
            apt.student = request.user
            apt.save()
            messages.success(request, f"Appointment booked with Prof. {apt.mentor.user.username}!")
            return redirect('q29_mentor_portal:my_appointments')
    else:
        form = MentorAppointmentForm(initial=initial)
    return render(request, 'q29_mentor_portal/form.html', {'form': form, 'title': 'Request Mentor Appointment'})

@login_required
def my_appointments(request):
    appointments = MentorAppointment.objects.filter(student=request.user).select_related('mentor__user').order_by('-appointment_date')
    return render(request, 'q29_mentor_portal/history.html', {'appointments': appointments})
