from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import StudentRecord

def home(request):
    total_students = StudentRecord.objects.count()
    return render(request, 'p01_student_info/home.html', {
        'welcome_msg': 'Welcome to the Student Information Portal!',
        'total_students': total_students
    })

def about(request):
    return render(request, 'p01_student_info/about.html')

def student_list(request):
    students = StudentRecord.objects.all().order_by('roll_no')
    return render(request, 'p01_student_info/list.html', {'students': students})

def student_detail(request, roll_no):
    try:
        student = get_object_or_404(StudentRecord, roll_no=roll_no)
    except Http404:
        return render(request, '404.html', {
            'error_message': f"Student with Roll No {roll_no} was not found."
        }, status=404)
    return render(request, 'p01_student_info/detail.html', {'student': student})
