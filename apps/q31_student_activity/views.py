from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Club, Activity, ActivityRegistration
from .forms import ActivityRegistrationForm

def activity_list(request):
    activities = Activity.objects.all().select_related('club').order_by('activity_date')
    pref = request.COOKIES.get('q31_pref', '')
    return render(request, 'q31_student_activity/list.html', {'activities': activities, 'pref': pref})

def activity_detail(request, pk):
    try:
        activity = get_object_or_404(Activity, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Activity #{pk} not found."}, status=404)
    response = render(request, 'q31_student_activity/detail.html', {'activity': activity})
    response.set_cookie('q31_pref', activity.club.name, max_age=86400)
    return response

@login_required
def register_activity(request, pk=None):
    initial = {}
    if pk:
        initial['activity'] = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        form = ActivityRegistrationForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            messages.success(request, f"Registered for {reg.activity.title}!")
            return redirect('q31_student_activity:my_registrations')
    else:
        form = ActivityRegistrationForm(initial=initial)
    return render(request, 'q31_student_activity/form.html', {'form': form, 'title': 'Register for Campus Activity'})

@login_required
def my_registrations(request):
    registrations = ActivityRegistration.objects.filter(user=request.user).select_related('activity__club').order_by('-registered_at')
    return render(request, 'q31_student_activity/history.html', {'registrations': registrations})

@login_required
def coordinator_panel(request):
    # Club coordinator permission check
    if not (request.user.groups.filter(name='Coordinator').exists() or request.user.is_staff):
        return HttpResponseForbidden("Coordinator group permission required.")
    all_regs = ActivityRegistration.objects.all().select_related('user', 'activity__club').order_by('-registered_at')
    return render(request, 'q31_student_activity/coordinator.html', {'registrations': all_regs})
