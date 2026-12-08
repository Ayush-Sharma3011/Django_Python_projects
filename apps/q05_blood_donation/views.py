from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import DonationDrive, VolunteerRegistration
from .forms import VolunteerForm

def drive_list(request):
    drives = DonationDrive.objects.all().order_by('drive_date')
    return render(request, 'q05_blood_donation/list.html', {'drives': drives})

def drive_detail(request, pk):
    try:
        drive = get_object_or_404(DonationDrive, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Blood Drive #{pk} was not found."}, status=404)
    return render(request, 'q05_blood_donation/detail.html', {'drive': drive})

@login_required
def register_volunteer(request, pk=None):
    initial = {}
    if pk:
        initial['drive'] = get_object_or_404(DonationDrive, pk=pk)
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            messages.success(request, f"Volunteer registration confirmed for {reg.drive.title}!")
            return redirect('q05_blood_donation:my_history')
    else:
        form = VolunteerForm(initial=initial)
    return render(request, 'q05_blood_donation/form.html', {'form': form, 'title': 'Register as Blood Donor / Volunteer'})

@login_required
def my_history(request):
    regs = VolunteerRegistration.objects.filter(user=request.user).select_related('drive')
    return render(request, 'q05_blood_donation/history.html', {'regs': regs})

@login_required
def organiser_view(request):
    if not (request.user.groups.filter(name='Organiser').exists() or request.user.is_staff):
        return HttpResponseForbidden("Forbidden: Organiser group access required.")
    all_regs = VolunteerRegistration.objects.all().select_related('user', 'drive').order_by('-registered_at')
    return render(request, 'q05_blood_donation/organiser.html', {'regs': all_regs})
