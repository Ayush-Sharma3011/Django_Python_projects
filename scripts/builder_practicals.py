import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def make_app_dirs(app_name):
    app_dir = BASE_DIR / 'apps' / app_name
    (app_dir / 'migrations').mkdir(parents=True, exist_ok=True)
    (app_dir / 'templates' / app_name).mkdir(parents=True, exist_ok=True)
    with open(app_dir / '__init__.py', 'w') as f:
        pass
    with open(app_dir / 'migrations' / '__init__.py', 'w') as f:
        pass
    return app_dir

def build_p1():
    app_dir = make_app_dirs('p01_student_info')
    with open(app_dir / 'apps.py', 'w') as f:
        f.write('''from django.apps import AppConfig

class P01StudentInfoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.p01_student_info'
    verbose_name = 'Practical 1: Student Information Website'
''')

    with open(app_dir / 'models.py', 'w') as f:
        f.write('''from django.db import models

class StudentRecord(models.Model):
    roll_no = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=100)
    semester = models.IntegerField(default=1)
    gpa = models.DecimalField(max_digits=3, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
''')

    with open(app_dir / 'views.py', 'w') as f:
        f.write('''from django.shortcuts import render, get_object_or_404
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
''')

    with open(app_dir / 'urls.py', 'w') as f:
        f.write('''from django.urls import path
from . import views

app_name = 'p01_student_info'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('students/', views.student_list, name='student_list'),
    path('student/<int:roll_no>/', views.student_detail, name='student_detail'),
]
''')

    with open(app_dir / 'admin.py', 'w') as f:
        f.write('''from django.contrib import admin
from .models import StudentRecord

@admin.register(StudentRecord)
class StudentRecordAdmin(admin.ModelAdmin):
    list_display = ('roll_no', 'name', 'email', 'course', 'semester', 'gpa', 'is_active')
    search_fields = ('name', 'roll_no', 'course')
    list_filter = ('course', 'semester', 'is_active')
''')

    tmpl = app_dir / 'templates' / 'p01_student_info'
    with open(tmpl / 'home.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 1 - Student Info Home{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="card p-4 border-0 shadow-sm bg-white mb-4">
        <h2 class="fw-bold text-primary"><i class="bi bi-mortarboard me-2"></i>Practical 1: Student Information Website</h2>
        <p class="lead text-muted">{{ welcome_msg }}</p>
        <div class="alert alert-info">
            <strong>Demonstrating:</strong> Views, URLs, DTL variables, loops, if-else, template inheritance, and 404 handling.
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'p01_student_info:student_list' %}" class="btn btn-primary"><i class="bi bi-people"></i> View All Students</a>
            <a href="{% url 'p01_student_info:about' %}" class="btn btn-outline-secondary"><i class="bi bi-info-circle"></i> About Page</a>
            <a href="{% url 'p01_student_info:student_detail' roll_no=99999 %}" class="btn btn-outline-danger"><i class="bi bi-bug"></i> Test Invalid Roll No (404)</a>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'about.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 1 - About{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="card p-4 border-0 shadow-sm bg-white">
        <h3 class="fw-bold mb-3">About Student Information System</h3>
        <p>This application was developed as part of <strong>INT253 Practical 1</strong> to demonstrate Django's MVT pattern, template inheritance using common headers and footers, and passing URL parameters.</p>
        <a href="{% url 'p01_student_info:home' %}" class="btn btn-outline-primary btn-sm"><i class="bi bi-arrow-left"></i> Back to Home</a>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'list.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 1 - Student Directory{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold"><i class="bi bi-people-fill text-primary me-2"></i>Student Directory</h3>
        <a href="{% url 'p01_student_info:home' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-house"></i> Home</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Roll No</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Course</th>
                        <th>Semester</th>
                        <th>GPA Status</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for s in students %}
                    <tr>
                        <td class="font-monospace fw-bold">{{ s.roll_no }}</td>
                        <td>{{ s.name }}</td>
                        <td>{{ s.email }}</td>
                        <td><span class="badge bg-secondary-subtle text-secondary border">{{ s.course }}</span></td>
                        <td>Sem {{ s.semester }}</td>
                        <td>
                            {% if s.gpa >= 8.5 %}
                                <span class="badge bg-success">Distinction ({{ s.gpa }})</span>
                            {% elif s.gpa >= 6.0 %}
                                <span class="badge bg-primary">First Class ({{ s.gpa }})</span>
                            {% else %}
                                <span class="badge bg-warning text-dark">Average ({{ s.gpa }})</span>
                            {% endif %}
                        </td>
                        <td>
                            <a href="{% url 'p01_student_info:student_detail' roll_no=s.roll_no %}" class="btn btn-sm btn-outline-primary"><i class="bi bi-person-lines-fill"></i> View Details</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="7" class="text-center py-4 text-muted">No student records found. Run Seed Demo Data from Hub!</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'detail.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 1 - Student {{ student.roll_no }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-person-badge-fill me-2"></i>Student Profile - {{ student.name }}</h5>
                </div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Roll Number:</strong> <span class="font-monospace">{{ student.roll_no }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Full Name:</strong> <span>{{ student.name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Email Address:</strong> <span>{{ student.email }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Course Program:</strong> <span>{{ student.course }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Current Semester:</strong> <span>Semester {{ student.semester }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>GPA Score:</strong> <span class="fw-bold">{{ student.gpa }} / 10.0</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Enrollment Status:</strong> 
                            {% if student.is_active %}<span class="badge bg-success">Active</span>{% else %}<span class="badge bg-danger">Inactive</span>{% endif %}
                        </li>
                    </ul>
                    <a href="{% url 'p01_student_info:student_list' %}" class="btn btn-outline-secondary"><i class="bi bi-arrow-left"></i> Back to Student Directory</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')
    print("Practical 1 built.")

def build_p2():
    app_dir = make_app_dirs('p02_student_registration')
    with open(app_dir / 'apps.py', 'w') as f:
        f.write('''from django.apps import AppConfig

class P02StudentRegistrationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.p02_student_registration'
    verbose_name = 'Practical 2: Student Registration Form'
''')

    with open(app_dir / 'models.py', 'w') as f:
        f.write('''from django.db import models

class RegistrationSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course}"
''')

    with open(app_dir / 'forms.py', 'w') as f:
        f.write('''from django import forms
from .models import RegistrationSubmission

class StudentRegistrationForm(forms.ModelForm):
    COURSE_CHOICES = [
        ('', '-- Select Course --'),
        ('B.Tech CSE', 'B.Tech Computer Science and Engineering'),
        ('B.Tech IT', 'B.Tech Information Technology'),
        ('BCA', 'Bachelor of Computer Applications'),
        ('MCA', 'Master of Computer Applications'),
        ('M.Tech AI', 'M.Tech Artificial Intelligence'),
    ]
    course = forms.ChoiceField(choices=COURSE_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = RegistrationSubmission
        fields = ['name', 'email', 'age', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'student@university.edu'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age (16-60)'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 16 or age > 60):
            raise forms.ValidationError("Age must be between 16 and 60 years.")
        return age

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 3:
            raise forms.ValidationError("Name must be at least 3 characters long.")
        return name
''')

    with open(app_dir / 'views.py', 'w') as f:
        f.write('''from django.shortcuts import render, redirect, get_object_or_404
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
''')

    with open(app_dir / 'urls.py', 'w') as f:
        f.write('''from django.urls import path
from . import views

app_name = 'p02_student_registration'

urlpatterns = [
    path('', views.register_view, name='register'),
    path('success/<int:pk>/', views.success_view, name='success'),
    path('all/', views.submission_list, name='list'),
]
''')

    with open(app_dir / 'admin.py', 'w') as f:
        f.write('''from django.contrib import admin
from .models import RegistrationSubmission

@admin.register(RegistrationSubmission)
class RegistrationSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'age', 'course', 'submitted_at')
    search_fields = ('name', 'email', 'course')
    list_filter = ('course', 'submitted_at')
''')

    tmpl = app_dir / 'templates' / 'p02_student_registration'
    with open(tmpl / 'form.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 2 - Student Registration{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white py-3 d-flex justify-content-between align-items-center">
                    <h5 class="mb-0"><i class="bi bi-file-earmark-person-fill me-2"></i>Practical 2: Student Registration Form</h5>
                    <a href="{% url 'p02_student_registration:list' %}" class="btn btn-sm btn-light">View All ({{ form.instance.pk|default:'' }})</a>
                </div>
                <div class="card-body p-4">
                    <div class="alert alert-secondary py-2 small mb-4">
                        <i class="bi bi-info-circle me-1"></i> Tests GET (display form), POST (submit), CSRF token, data validation (e.g. age between 16-60), and POST-Redirect-GET pattern.
                    </div>
                    <form method="post" novalidate>
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label fw-semibold small">{{ field.label }}</label>
                                {{ field }}
                                {% for error in field.errors %}
                                    <div class="text-danger small mt-1"><i class="bi bi-exclamation-triangle"></i> {{ error }}</div>
                                {% endfor %}
                            </div>
                        {% endfor %}
                        <button type="submit" class="btn btn-success w-100 py-2">
                            <i class="bi bi-send-check-fill me-1"></i> Submit Registration (POST)
                        </button>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'success.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 2 - Registration Successful{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm text-center p-4">
                <div class="display-3 text-success mb-3"><i class="bi bi-check-circle-fill"></i></div>
                <h3 class="fw-bold mb-2">Registration Submitted Successfully!</h3>
                <p class="text-muted mb-4">POST-Redirect-GET pattern successfully demonstrated. The details are safely persisted in SQLite.</p>
                <div class="card bg-light border text-start p-3 mb-4">
                    <ul class="list-unstyled mb-0">
                        <li><strong>Student Name:</strong> {{ reg.name }}</li>
                        <li><strong>Email Address:</strong> {{ reg.email }}</li>
                        <li><strong>Age:</strong> {{ reg.age }} years</li>
                        <li><strong>Course Selected:</strong> {{ reg.course }}</li>
                        <li><strong>Timestamp:</strong> {{ reg.submitted_at }}</li>
                    </ul>
                </div>
                <div class="d-flex justify-content-center gap-2">
                    <a href="{% url 'p02_student_registration:register' %}" class="btn btn-outline-success"><i class="bi bi-plus-circle"></i> Register Another</a>
                    <a href="{% url 'p02_student_registration:list' %}" class="btn btn-primary"><i class="bi bi-list-check"></i> View All Registrations</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'list.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 2 - Submitted Registrations{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold"><i class="bi bi-card-checklist text-success me-2"></i>All Student Registrations</h3>
        <a href="{% url 'p02_student_registration:register' %}" class="btn btn-success btn-sm"><i class="bi bi-plus"></i> New Registration</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>#</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Age</th>
                        <th>Course</th>
                        <th>Submitted At</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in submissions %}
                    <tr>
                        <td>{{ r.id }}</td>
                        <td class="fw-bold">{{ r.name }}</td>
                        <td>{{ r.email }}</td>
                        <td>{{ r.age }}</td>
                        <td><span class="badge bg-success-subtle text-success border">{{ r.course }}</span></td>
                        <td class="small text-muted">{{ r.submitted_at }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No student registrations submitted yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''')
    print("Practical 2 built.")

def build_p3():
    app_dir = make_app_dirs('p03_student_management')
    with open(app_dir / 'apps.py', 'w') as f:
        f.write('''from django.apps import AppConfig

class P03StudentManagementConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.p03_student_management'
    verbose_name = 'Practical 3: Student Management System'
''')

    with open(app_dir / 'models.py', 'w') as f:
        f.write('''from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    hod_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.code} - {self.name}"

class ManagedStudent(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='students')
    roll_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    admission_year = models.IntegerField(default=2024)

    def __str__(self):
        return f"{self.roll_number} - {self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
''')

    with open(app_dir / 'forms.py', 'w') as f:
        f.write('''from django import forms
from .models import ManagedStudent, Department

class ManagedStudentForm(forms.ModelForm):
    class Meta:
        model = ManagedStudent
        fields = ['department', 'roll_number', 'first_name', 'last_name', 'email', 'phone', 'admission_year']
        widgets = {
            'department': forms.Select(attrs={'class': 'form-select'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 12401001'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'admission_year': forms.NumberInput(attrs={'class': 'form-control'}),
        }
''')

    with open(app_dir / 'views.py', 'w') as f:
        f.write('''from django.shortcuts import render, redirect, get_object_or_404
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
''')

    with open(app_dir / 'urls.py', 'w') as f:
        f.write('''from django.urls import path
from . import views

app_name = 'p03_student_management'

urlpatterns = [
    path('', views.student_list, name='list'),
    path('student/<int:pk>/', views.student_detail, name='detail'),
    path('student/new/', views.student_create, name='create'),
    path('departments/', views.department_list, name='departments'),
]
''')

    with open(app_dir / 'admin.py', 'w') as f:
        f.write('''from django.contrib import admin
from .models import Department, ManagedStudent

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'hod_name')
    search_fields = ('name', 'code', 'hod_name')

@admin.register(ManagedStudent)
class ManagedStudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'full_name', 'department', 'email', 'phone', 'admission_year')
    search_fields = ('roll_number', 'first_name', 'last_name', 'email')
    list_filter = ('department', 'admission_year')
''')

    tmpl = app_dir / 'templates' / 'p03_student_management'
    with open(tmpl / 'list.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 3 - Student Management System{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <h3 class="fw-bold mb-0"><i class="bi bi-person-gear text-primary me-2"></i>Student Management System</h3>
            <p class="text-muted small mb-0">Practical 3: Models, ForeignKeys, ORM, Admin & Permissions</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'p03_student_management:departments' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-buildings"></i> Departments</a>
            <a href="{% url 'p03_student_management:create' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus-circle"></i> Add Student</a>
        </div>
    </div>

    <!-- Filter by Department -->
    <div class="card p-3 border-0 shadow-sm mb-4">
        <form method="get" class="d-flex align-items-center gap-2">
            <span class="small fw-semibold text-muted">Filter by Department:</span>
            <select name="dept" class="form-select form-select-sm w-auto" onchange="this.form.submit()">
                <option value="">-- All Departments --</option>
                {% for d in departments %}
                    <option value="{{ d.id }}" {% if selected_dept == d.id|stringformat:"s" %}selected{% endif %}>{{ d.name }}</option>
                {% endfor %}
            </select>
            {% if selected_dept %}
                <a href="{% url 'p03_student_management:list' %}" class="btn btn-outline-secondary btn-sm">Clear</a>
            {% endif %}
        </form>
    </div>

    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Roll Number</th>
                        <th>Student Name</th>
                        <th>Department</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Year</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for s in students %}
                    <tr>
                        <td class="font-monospace fw-bold">{{ s.roll_number }}</td>
                        <td>{{ s.full_name }}</td>
                        <td><span class="badge bg-primary-subtle text-primary border">{{ s.department.code }}</span></td>
                        <td>{{ s.email }}</td>
                        <td>{{ s.phone }}</td>
                        <td>{{ s.admission_year }}</td>
                        <td>
                            <a href="{% url 'p03_student_management:detail' pk=s.pk %}" class="btn btn-sm btn-outline-primary"><i class="bi bi-eye"></i> View</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="7" class="text-center py-4 text-muted">No student records found in this department.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'detail.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 3 - Student Profile{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-person-lines-fill me-2"></i>{{ student.full_name }}</h5>
                </div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Roll Number:</strong> <span class="font-monospace">{{ student.roll_number }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Department:</strong> <span>{{ student.department.name }} ({{ student.department.code }})</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Head of Dept:</strong> <span>{{ student.department.hod_name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Email:</strong> <span>{{ student.email }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Phone:</strong> <span>{{ student.phone }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Admission Year:</strong> <span>{{ student.admission_year }}</span></li>
                    </ul>
                    <a href="{% url 'p03_student_management:list' %}" class="btn btn-outline-secondary"><i class="bi bi-arrow-left"></i> Back to Student List</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'form.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 3 - {{ title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-person-plus-fill me-2"></i>{{ title }}</h5>
                </div>
                <div class="card-body p-4">
                    <form method="post">
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label small fw-semibold">{{ field.label }}</label>
                                {{ field }}
                                {% for err in field.errors %}
                                    <div class="text-danger small mt-1">{{ err }}</div>
                                {% endfor %}
                            </div>
                        {% endfor %}
                        <div class="d-flex justify-content-between mt-4">
                            <a href="{% url 'p03_student_management:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary"><i class="bi bi-check2-circle"></i> Save Student Record</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'departments.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Practical 3 - Academic Departments{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold"><i class="bi bi-buildings text-primary me-2"></i>Academic Departments</h3>
        <a href="{% url 'p03_student_management:list' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-arrow-left"></i> Back to Students</a>
    </div>
    <div class="row g-4">
        {% for d in departments %}
        <div class="col-md-6">
            <div class="card border-0 shadow-sm h-100">
                <div class="card-header bg-white d-flex justify-content-between align-items-center">
                    <span class="badge bg-primary fs-6">{{ d.code }}</span>
                    <span class="badge bg-secondary-subtle text-secondary">{{ d.students.count }} Students</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ d.name }}</h5>
                    <p class="text-muted small mb-3"><strong>Head of Department:</strong> {{ d.hod_name }}</p>
                    <a href="{% url 'p03_student_management:list' %}?dept={{ d.id }}" class="btn btn-outline-primary btn-sm"><i class="bi bi-people"></i> View Enrolled Students</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No departments found.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''')
    print("Practical 3 built.")

if __name__ == '__main__':
    build_p1()
    build_p2()
    build_p3()
    print("All Practicals Built Successfully!")
