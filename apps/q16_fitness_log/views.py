from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import WorkoutEntry
from .forms import WorkoutForm

@login_required
def workout_list(request):
    # Ownership: User sees ONLY their own workouts
    workouts = WorkoutEntry.objects.filter(user=request.user).order_by('-workout_date')
    return render(request, 'q16_fitness_log/list.html', {'workouts': workouts})

@login_required
def workout_detail(request, pk):
    try:
        workout = get_object_or_404(WorkoutEntry, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Workout entry #{pk} was not found."}, status=404)
    # Strict ownership check
    if workout.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("Access Denied: You cannot view other members' personal workout logs.")
    return render(request, 'q16_fitness_log/detail.html', {'workout': workout})

@login_required
def log_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            w = form.save(commit=False)
            w.user = request.user
            w.save()
            messages.success(request, f"Workout '{w.activity}' recorded successfully!")
            return redirect('q16_fitness_log:list')
    else:
        form = WorkoutForm()
    return render(request, 'q16_fitness_log/form.html', {'form': form, 'title': 'Log New Workout'})
