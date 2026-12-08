from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import CommunityEvent, VolunteerSignup
from .forms import VolunteerSignupForm

def event_list(request):
    events = CommunityEvent.objects.all().order_by('event_date')
    return render(request, 'q24_community_event/list.html', {'events': events})

def event_detail(request, pk):
    try:
        event = get_object_or_404(CommunityEvent, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Community event #{pk} not found."}, status=404)
    return render(request, 'q24_community_event/detail.html', {'event': event})

@login_required
def signup_event(request, pk=None):
    initial = {}
    if pk:
        initial['event'] = get_object_or_404(CommunityEvent, pk=pk)
    if request.method == 'POST':
        form = VolunteerSignupForm(request.POST)
        if form.is_valid():
            s = form.save(commit=False)
            s.user = request.user
            s.save()
            messages.success(request, f"Volunteer signup for '{s.event.title}' confirmed!")
            return redirect('q24_community_event:my_signups')
    else:
        form = VolunteerSignupForm(initial=initial)
    return render(request, 'q24_community_event/form.html', {'form': form, 'title': 'Volunteer for Event'})

@login_required
def my_signups(request):
    signups = VolunteerSignup.objects.filter(user=request.user).select_related('event')
    return render(request, 'q24_community_event/history.html', {'signups': signups})

@login_required
def coordinator_roster(request):
    if not (request.user.groups.filter(name='Coordinator').exists() or request.user.is_staff):
        return HttpResponseForbidden("Coordinator group permission required.")
    signups = VolunteerSignup.objects.all().select_related('user', 'event').order_by('-signed_up_at')
    return render(request, 'q24_community_event/roster.html', {'signups': signups})
