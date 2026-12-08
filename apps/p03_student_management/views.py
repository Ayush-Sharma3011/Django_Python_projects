from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Department, ManagedStudent
from .forms import ManagedStudentForm

def student_list(request):
    dept_id = request.GET.get('dept')
    departments = Department.objects.all()
    if dept_id:
        students = ManagedStudent.objects.filter(department_id=dept_id).select_related('department')
    else:
        students = ManagedStudent.objects.all().select_related('department')
    return render(request, 'p03_student_management/list.html', {
        'students': students,
        'departments': departments,
        'selected_dept': dept_id,
    })

def student_detail(request, pk):
    student = get_object_or_404(ManagedStudent, pk=pk)
    return render(request, 'p03_student_management/detail.html', {'student': student})

@login_required
def student_create(request):
    if request.method == 'POST':
        form = ManagedStudentForm(request.POST)
        if form.is_valid():
            s = form.save()
            messages.success(request, f"Student {s.full_name} added successfully!")
            return redirect('p03_student_management:detail', pk=s.pk)
    else:
        form = ManagedStudentForm()
    return render(request, 'p03_student_management/form.html', {'form': form, 'title': 'Add New Student'})

def department_list(request):
    departments = Department.objects.prefetch_related('students').all()
    return render(request, 'p03_student_management/departments.html', {'departments': departments})
