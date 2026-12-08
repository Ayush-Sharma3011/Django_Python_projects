from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ServiceProvider, ServiceAppointment
from .forms import ServiceAppointmentForm

def service_list(request):
    providers = ServiceProvider.objects.all().order_by('service_type')
    return render(request, 'q10_service_directory/list.html', {'providers': providers})

def service_detail(request, pk):
    try:
        provider = get_object_or_404(ServiceProvider, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Provider #{pk} was not found."}, status=404)
    return render(request, 'q10_service_directory/detail.html', {'provider': provider})

@login_required
def book_appointment(request, pk=None):
    initial = {}
    if pk:
        initial['provider'] = get_object_or_404(ServiceProvider, pk=pk)
    if request.method == 'POST':
        form = ServiceAppointmentForm(request.POST)
        if form.is_valid():
            apt = form.save(commit=False)
            apt.user = request.user
            apt.save()
            messages.success(request, f"Appointment booked with {apt.provider.name} for {apt.appointment_date}!")
            return redirect('q10_service_directory:my_appointments')
    else:
        form = ServiceAppointmentForm(initial=initial)
    return render(request, 'q10_service_directory/form.html', {'form': form, 'title': 'Book Service Appointment'})

@login_required
def my_appointments(request):
    # Strict ownership: User can access only their own appointments
    appointments = ServiceAppointment.objects.filter(user=request.user).select_related('provider').order_by('-appointment_date')
    return render(request, 'q10_service_directory/history.html', {'appointments': appointments})
