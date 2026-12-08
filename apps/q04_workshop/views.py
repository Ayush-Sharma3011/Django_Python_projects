from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import Workshop, Registration
from .forms import WorkshopRegistrationForm

def workshop_list(request):
    workshops = Workshop.objects.all().order_by('date')
    selected_ws_id = request.session.get('last_registered_workshop')
    return render(request, 'q04_workshop/list.html', {
        'workshops': workshops,
        'selected_ws_id': selected_ws_id,
    })

def workshop_detail(request, pk):
    try:
        workshop = get_object_or_404(Workshop, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Workshop #{pk} was not found."}, status=404)
    user_registered = False
    if request.user.is_authenticated:
        user_registered = Registration.objects.filter(user=request.user, workshop=workshop).exists()
    return render(request, 'q04_workshop/detail.html', {'workshop': workshop, 'user_registered': user_registered})

@login_required
def register_workshop(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    if workshop.seats_left <= 0:
        messages.error(request, "Sorry, this workshop is already at full capacity.")
        return redirect('q04_workshop:detail', pk=pk)
    if Registration.objects.filter(user=request.user, workshop=workshop).exists():
        messages.warning(request, "You are already registered for this workshop.")
        return redirect('q04_workshop:my_history')

    if request.method == 'POST':
        form = WorkshopRegistrationForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.workshop = workshop
            reg.save()
            # Retain confirmation state in session
            request.session['last_registered_workshop'] = workshop.id
            request.session['confirmation_code'] = reg.confirmation_code
            messages.success(request, f"Successfully registered for '{workshop.title}'! Code: {reg.confirmation_code}")
            return redirect('q04_workshop:my_history')
    else:
        form = WorkshopRegistrationForm()
    return render(request, 'q04_workshop/form.html', {'form': form, 'workshop': workshop})

@login_required
def my_history(request):
    registrations = Registration.objects.filter(user=request.user).select_related('workshop').order_by('-registered_at')
    last_code = request.session.get('confirmation_code', '')
    return render(request, 'q04_workshop/history.html', {'registrations': registrations, 'last_code': last_code})
