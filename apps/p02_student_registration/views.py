from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import StudentRegistrationForm
from .models import RegistrationSubmission

def register_view(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            reg = form.save()
            messages.success(request, f"Registration successful for {reg.name}!")
            # POST-Redirect-GET pattern: redirecting after successful POST
            return redirect('p02_student_registration:success', pk=reg.pk)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = StudentRegistrationForm()
    return render(request, 'p02_student_registration/form.html', {'form': form})

def success_view(request, pk):
    reg = get_object_or_404(RegistrationSubmission, pk=pk)
    return render(request, 'p02_student_registration/success.html', {'reg': reg})

def submission_list(request):
    submissions = RegistrationSubmission.objects.all().order_by('-submitted_at')
    return render(request, 'p02_student_registration/list.html', {'submissions': submissions})
