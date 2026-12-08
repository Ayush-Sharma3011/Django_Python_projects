from generate_q03_to_q31 import build_app

def build_q8():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Equipment(models.Model):
    name = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=50, unique=True)
    category = models.CharField(max_length=50)
    description = models.TextField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.serial_number})"

class BorrowRequest(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Returned', 'Returned'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='equipment_borrows')
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='borrow_requests')
    borrow_date = models.DateField()
    return_date = models.DateField()
    purpose = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} -> {self.equipment.name}"
'''
    f = '''from django import forms
from .models import BorrowRequest

class BorrowRequestForm(forms.ModelForm):
    class Meta:
        model = BorrowRequest
        fields = ['equipment', 'borrow_date', 'return_date', 'purpose']
        widgets = {
            'equipment': forms.Select(attrs={'class': 'form-select'}),
            'borrow_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'return_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'purpose': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Project or experiment details...'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        b_date = cleaned_data.get('borrow_date')
        r_date = cleaned_data.get('return_date')
        if b_date and r_date and r_date < b_date:
            raise forms.ValidationError("Return date cannot be earlier than borrow date.")
        return cleaned_data
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Equipment, BorrowRequest
from .forms import BorrowRequestForm

def equipment_list(request):
    items = Equipment.objects.all().order_by('name')
    return render(request, 'q08_equipment_desk/list.html', {'items': items})

def equipment_detail(request, pk):
    try:
        item = get_object_or_404(Equipment, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Equipment #{pk} not found in lab records."}, status=404)
    return render(request, 'q08_equipment_desk/detail.html', {'item': item})

@login_required
def request_borrow(request, pk=None):
    initial = {}
    if pk:
        initial['equipment'] = get_object_or_404(Equipment, pk=pk)
    if request.method == 'POST':
        form = BorrowRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()
            messages.success(request, f"Borrow request for '{req.equipment.name}' submitted to Lab Staff!")
            return redirect('q08_equipment_desk:my_history')
    else:
        form = BorrowRequestForm(initial=initial)
    return render(request, 'q08_equipment_desk/form.html', {'form': form, 'title': 'Request Media Equipment'})

@login_required
def my_history(request):
    requests = BorrowRequest.objects.filter(user=request.user).select_related('equipment').order_by('-requested_at')
    return render(request, 'q08_equipment_desk/history.html', {'requests': requests})

@login_required
def lab_staff_desk(request):
    if not (request.user.groups.filter(name='LabStaff').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access restricted to Lab Staff group.")
    all_requests = BorrowRequest.objects.all().select_related('user', 'equipment').order_by('-requested_at')
    return render(request, 'q08_equipment_desk/staff.html', {'requests': all_requests})

@login_required
def update_status(request, pk, status):
    if not (request.user.groups.filter(name='LabStaff').exists() or request.user.is_staff):
        return HttpResponseForbidden("Lab staff permission required.")
    req = get_object_or_404(BorrowRequest, pk=pk)
    req.status = status
    req.save()
    messages.info(request, f"Request #{pk} updated to {status}.")
    return redirect('q08_equipment_desk:staff')
'''
    u = '''from django.urls import path
from . import views

app_name = 'q08_equipment_desk'

urlpatterns = [
    path('', views.equipment_list, name='list'),
    path('item/<int:pk>/', views.equipment_detail, name='detail'),
    path('borrow/', views.request_borrow, name='borrow'),
    path('borrow/<int:pk>/', views.request_borrow, name='borrow_item'),
    path('my/', views.my_history, name='my_history'),
    path('staff/', views.lab_staff_desk, name='staff'),
    path('status/<int:pk>/<str:status>/', views.update_status, name='update_status'),
]
'''
    a = '''from django.contrib import admin
from .models import Equipment, BorrowRequest

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'serial_number', 'category', 'is_available')
    search_fields = ('name', 'serial_number')

@admin.register(BorrowRequest)
class BorrowRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'equipment', 'borrow_date', 'return_date', 'status')
    list_filter = ('status', 'borrow_date')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q8 - Media Lab Equipment{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q8</span>
            <h3 class="fw-bold mb-0">Equipment Borrowing Desk</h3>
            <p class="text-muted small mb-0">Browse media lab cameras, microphones, projectors, and sensors.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q08_equipment_desk:staff' %}" class="btn btn-warning btn-sm"><i class="bi bi-shield-lock"></i> Lab Staff Desk</a>
            <a href="{% url 'q08_equipment_desk:my_history' %}" class="btn btn-outline-secondary btn-sm">My Borrow Requests</a>
            <a href="{% url 'q08_equipment_desk:borrow' %}" class="btn btn-primary btn-sm">Borrow Item</a>
        </div>
    </div>
    <div class="row g-4">
        {% for e in items %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ e.category }}</span>
                    {% if e.is_available %}<span class="badge bg-success">Available</span>{% else %}<span class="badge bg-danger">In Use</span>{% endif %}
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ e.name }}</h5>
                    <p class="small text-muted mb-2">SN: <code>{{ e.serial_number }}</code></p>
                    <p class="small text-secondary">{{ e.description|truncatewords:15 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q08_equipment_desk:detail' pk=e.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q08_equipment_desk:borrow_item' pk=e.pk %}" class="btn btn-primary btn-sm">Borrow</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No equipment records available.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q8 - {{ item.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ item.name }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ item.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Serial Number:</strong> <code>{{ item.serial_number }}</code></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Category:</strong> <span>{{ item.category }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Status:</strong> 
                            {% if item.is_available %}<span class="badge bg-success">Available</span>{% else %}<span class="badge bg-danger">Borrowed</span>{% endif %}
                        </li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q08_equipment_desk:list' %}" class="btn btn-outline-secondary">Back</a>
                        <a href="{% url 'q08_equipment_desk:borrow_item' pk=item.pk %}" class="btn btn-primary">Request to Borrow</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q8 - Request Borrow{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ title }}</h5></div>
                <div class="card-body p-4">
                    <form method="post">
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label small fw-semibold">{{ field.label }}</label>
                                {{ field }}
                                {% for err in field.errors %}<div class="text-danger small mt-1">{{ err }}</div>{% endfor %}
                            </div>
                        {% endfor %}
                        <div class="d-flex justify-content-between mt-4">
                            <a href="{% url 'q08_equipment_desk:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Request</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'history.html': '''{% extends 'base.html' %}
{% block title %}Q8 - My Borrow History{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Equipment Borrow Requests</h3>
        <a href="{% url 'q08_equipment_desk:list' %}" class="btn btn-primary btn-sm">Equipment List</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Equipment</th><th>Borrow Date</th><th>Return Date</th><th>Purpose</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for r in requests %}
                    <tr>
                        <td class="fw-bold">{{ r.equipment.name }}</td>
                        <td>{{ r.borrow_date }}</td>
                        <td>{{ r.return_date }}</td>
                        <td>{{ r.purpose|truncatewords:10 }}</td>
                        <td>
                            {% if r.status == 'Approved' %}<span class="badge bg-success">Approved</span>
                            {% elif r.status == 'Returned' %}<span class="badge bg-info text-dark">Returned</span>
                            {% elif r.status == 'Rejected' %}<span class="badge bg-danger">Rejected</span>
                            {% else %}<span class="badge bg-warning text-dark">Pending</span>{% endif %}
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No borrow requests found.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'staff.html': '''{% extends 'base.html' %}
{% block title %}Q8 - Lab Staff Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Lab Staff Approval Desk</h3>
        <a href="{% url 'q08_equipment_desk:list' %}" class="btn btn-outline-secondary btn-sm">Public List</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>User</th><th>Item</th><th>Borrow Window</th><th>Status</th><th>Actions</th></tr>
                </thead>
                <tbody>
                    {% for r in requests %}
                    <tr>
                        <td class="fw-bold">{{ r.user.username }}</td>
                        <td>{{ r.equipment.name }}</td>
                        <td>{{ r.borrow_date }} to {{ r.return_date }}</td>
                        <td><span class="badge bg-secondary">{{ r.status }}</span></td>
                        <td>
                            <div class="btn-group btn-group-sm">
                                <a href="{% url 'q08_equipment_desk:update_status' pk=r.pk status='Approved' %}" class="btn btn-outline-success">Approve</a>
                                <a href="{% url 'q08_equipment_desk:update_status' pk=r.pk status='Returned' %}" class="btn btn-outline-info">Mark Returned</a>
                                <a href="{% url 'q08_equipment_desk:update_status' pk=r.pk status='Rejected' %}" class="btn btn-outline-danger">Reject</a>
                            </div>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No borrow requests logged.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q08_equipment_desk', 'Q8: Equipment Borrowing Desk', m, f, v, u, a, tmpl)

def build_q9():
    m = '''from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    instructor = models.CharField(max_length=100)
    duration_weeks = models.IntegerField(default=8)
    fee = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)
    description = models.TextField()

    def __str__(self):
        return f"{self.code} - {self.title}"

class CourseEnquiry(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enquiry: {self.name} for {self.course.code}"
'''
    f = '''from django import forms
from .models import CourseEnquiry

class CourseEnquiryForm(forms.ModelForm):
    class Meta:
        model = CourseEnquiry
        fields = ['course', 'name', 'email', 'phone', 'message']
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Your questions regarding syllabus, timings, etc.'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Course, CourseEnquiry
from .forms import CourseEnquiryForm

def course_list(request):
    courses = Course.objects.all().order_by('code')
    pref_code = request.COOKIES.get('q9_pref_course', '')
    return render(request, 'q09_course_enquiry/list.html', {'courses': courses, 'pref_code': pref_code})

def course_detail(request, pk):
    try:
        course = get_object_or_404(Course, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Course #{pk} is not offered currently."}, status=404)
    response = render(request, 'q09_course_enquiry/detail.html', {'course': course})
    # Remember user preference via cookie
    response.set_cookie('q9_pref_course', course.code, max_age=86400)
    return response

def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['course'] = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseEnquiryForm(request.POST)
        if form.is_valid():
            enq = form.save()
            messages.success(request, f"Thank you {enq.name}! Your enquiry for {enq.course.title} has been logged.")
            return redirect('q09_course_enquiry:list')
    else:
        form = CourseEnquiryForm(initial=initial)
    return render(request, 'q09_course_enquiry/form.html', {'form': form, 'title': 'Send Course Enquiry'})

@login_required
def staff_enquiry_list(request):
    # Protected staff enquiry view
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Forbidden: Staff group permission required.")
    enquiries = CourseEnquiry.objects.all().select_related('course').order_by('-submitted_at')
    return render(request, 'q09_course_enquiry/staff.html', {'enquiries': enquiries})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q09_course_enquiry'

urlpatterns = [
    path('', views.course_list, name='list'),
    path('course/<int:pk>/', views.course_detail, name='detail'),
    path('enquire/', views.submit_enquiry, name='enquire'),
    path('enquire/<int:pk>/', views.submit_enquiry, name='enquire_course'),
    path('staff/', views.staff_enquiry_list, name='staff_list'),
]
'''
    a = '''from django.contrib import admin
from .models import Course, CourseEnquiry

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'instructor', 'duration_weeks', 'fee')
    search_fields = ('code', 'title', 'instructor')

@admin.register(CourseEnquiry)
class CourseEnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'course', 'phone', 'submitted_at')
    list_filter = ('course', 'submitted_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q9 - Course Catalogue{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q9</span>
            <h3 class="fw-bold mb-0">Online Course Directory</h3>
            <p class="text-muted small mb-0">Explore professional and academic courses or submit an admission enquiry.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q09_course_enquiry:staff_list' %}" class="btn btn-warning btn-sm"><i class="bi bi-shield-lock"></i> Staff Enquiries</a>
            <a href="{% url 'q09_course_enquiry:enquire' %}" class="btn btn-primary btn-sm">General Enquiry</a>
        </div>
    </div>
    {% if pref_code %}
        <div class="alert alert-info py-2 small mb-3">
            <i class="bi bi-cookie"></i> <strong>Cookie Preference:</strong> You previously viewed course <code>{{ pref_code }}</code>.
        </div>
    {% endif %}
    <div class="row g-4">
        {% for c in courses %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ c.code }}</span>
                    <span class="badge bg-success">Rs. {{ c.fee }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ c.title }}</h5>
                    <p class="small text-muted mb-2"><i class="bi bi-person"></i> {{ c.instructor }} | {{ c.duration_weeks }} Weeks</p>
                    <p class="small text-secondary">{{ c.description|truncatewords:18 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q09_course_enquiry:detail' pk=c.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q09_course_enquiry:enquire_course' pk=c.pk %}" class="btn btn-primary btn-sm">Enquire</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No courses listed.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q9 - {{ course.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ course.code }}: {{ course.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ course.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Instructor:</strong> <span>{{ course.instructor }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Duration:</strong> <span>{{ course.duration_weeks }} Weeks</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Tuition Fee:</strong> <span class="fw-bold text-success">Rs. {{ course.fee }}</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q09_course_enquiry:list' %}" class="btn btn-outline-secondary">Back</a>
                        <a href="{% url 'q09_course_enquiry:enquire_course' pk=course.pk %}" class="btn btn-primary">Enquire about this Course</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q9 - Course Enquiry{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ title }}</h5></div>
                <div class="card-body p-4">
                    <form method="post">
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label small fw-semibold">{{ field.label }}</label>
                                {{ field }}
                                {% for err in field.errors %}<div class="text-danger small mt-1">{{ err }}</div>{% endfor %}
                            </div>
                        {% endfor %}
                        <div class="d-flex justify-content-between mt-4">
                            <a href="{% url 'q09_course_enquiry:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Send Enquiry</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'staff.html': '''{% extends 'base.html' %}
{% block title %}Q9 - Staff Enquiry Inbox{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Staff Enquiry Review Desk</h3>
        <a href="{% url 'q09_course_enquiry:list' %}" class="btn btn-outline-secondary btn-sm">Public Directory</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Applicant</th><th>Email</th><th>Phone</th><th>Course</th><th>Message</th><th>Date</th></tr>
                </thead>
                <tbody>
                    {% for e in enquiries %}
                    <tr>
                        <td class="fw-bold">{{ e.name }}</td>
                        <td>{{ e.email }}</td>
                        <td>{{ e.phone }}</td>
                        <td><span class="badge bg-primary">{{ e.course.code }}</span></td>
                        <td>{{ e.message|truncatewords:15 }}</td>
                        <td class="small text-muted">{{ e.submitted_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No student enquiries received yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q09_course_enquiry', 'Q9: Online Course Enquiry', m, f, v, u, a, tmpl)

def build_q10():
    m = '''from django.db import models
from django.contrib.auth.models import User

class ServiceProvider(models.Model):
    name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    hourly_rate = models.DecimalField(max_digits=6, decimal_places=2, default=300.0)

    def __str__(self):
        return f"{self.name} ({self.service_type})"

class ServiceAppointment(models.Model):
    STATUS_CHOICES = [('Confirmed', 'Confirmed'), ('Pending', 'Pending'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='service_appointments')
    provider = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=50)
    problem_notes = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} -> {self.provider.name} on {self.appointment_date}"
'''
    f = '''from django import forms
from .models import ServiceAppointment

class ServiceAppointmentForm(forms.ModelForm):
    TIME_SLOTS = [
        ('09:00 AM - 11:00 AM', 'Morning (09:00 AM - 11:00 AM)'),
        ('11:30 AM - 01:30 PM', 'Noon (11:30 AM - 01:30 PM)'),
        ('02:30 PM - 04:30 PM', 'Afternoon (02:30 PM - 04:30 PM)'),
        ('05:00 PM - 07:00 PM', 'Evening (05:00 PM - 07:00 PM)'),
    ]
    time_slot = forms.ChoiceField(choices=TIME_SLOTS, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = ServiceAppointment
        fields = ['provider', 'appointment_date', 'time_slot', 'problem_notes']
        widgets = {
            'provider': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'problem_notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe issue or work needed...'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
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
'''
    u = '''from django.urls import path
from . import views

app_name = 'q10_service_directory'

urlpatterns = [
    path('', views.service_list, name='list'),
    path('provider/<int:pk>/', views.service_detail, name='detail'),
    path('book/', views.book_appointment, name='book'),
    path('book/<int:pk>/', views.book_appointment, name='book_provider'),
    path('my/', views.my_appointments, name='my_appointments'),
]
'''
    a = '''from django.contrib import admin
from .models import ServiceProvider, ServiceAppointment

@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_type', 'phone', 'email', 'hourly_rate')
    search_fields = ('name', 'service_type')

@admin.register(ServiceAppointment)
class ServiceAppointmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'provider', 'appointment_date', 'time_slot', 'status')
    list_filter = ('status', 'appointment_date')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q10 - Local Service Directory{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q10</span>
            <h3 class="fw-bold mb-0">Local Service Directory</h3>
            <p class="text-muted small mb-0">Browse neighbourhood electricians, plumbers, tutors, and cleaners.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q10_service_directory:my_appointments' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-calendar-check"></i> My Appointments</a>
            <a href="{% url 'q10_service_directory:book' %}" class="btn btn-primary btn-sm">Book Service</a>
        </div>
    </div>
    <div class="row g-4">
        {% for p in providers %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-dark">{{ p.service_type }}</span>
                    <span class="badge bg-success">Rs. {{ p.hourly_rate }}/hr</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ p.name }}</h5>
                    <p class="small text-muted mb-1"><i class="bi bi-telephone"></i> {{ p.phone }}</p>
                    <p class="small text-secondary"><i class="bi bi-geo-alt"></i> {{ p.address }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q10_service_directory:detail' pk=p.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q10_service_directory:book_provider' pk=p.pk %}" class="btn btn-primary btn-sm">Book Appointment</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No service providers registered.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q10 - {{ provider.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ provider.name }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Specialty Service:</strong> <span>{{ provider.service_type }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Rate:</strong> <span class="fw-bold text-success">Rs. {{ provider.hourly_rate }} / hr</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Phone:</strong> <span>{{ provider.phone }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Email:</strong> <span>{{ provider.email }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Service Area:</strong> <span>{{ provider.address }}</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q10_service_directory:list' %}" class="btn btn-outline-secondary">Back</a>
                        <a href="{% url 'q10_service_directory:book_provider' pk=provider.pk %}" class="btn btn-primary">Book Now</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q10 - Book Appointment{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ title }}</h5></div>
                <div class="card-body p-4">
                    <form method="post">
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label small fw-semibold">{{ field.label }}</label>
                                {{ field }}
                                {% for err in field.errors %}<div class="text-danger small mt-1">{{ err }}</div>{% endfor %}
                            </div>
                        {% endfor %}
                        <div class="d-flex justify-content-between mt-4">
                            <a href="{% url 'q10_service_directory:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Confirm Appointment</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'history.html': '''{% extends 'base.html' %}
{% block title %}Q10 - My Appointments{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <h3 class="fw-bold mb-0">My Service Appointments</h3>
            <p class="text-muted small mb-0">Strict ownership check: You only have access to your personal appointments.</p>
        </div>
        <a href="{% url 'q10_service_directory:list' %}" class="btn btn-primary btn-sm">Find Provider</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Provider</th><th>Service</th><th>Date</th><th>Slot</th><th>Notes</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for a in appointments %}
                    <tr>
                        <td class="fw-bold">{{ a.provider.name }}</td>
                        <td><span class="badge bg-secondary">{{ a.provider.service_type }}</span></td>
                        <td>{{ a.appointment_date }}</td>
                        <td>{{ a.time_slot }}</td>
                        <td>{{ a.problem_notes|truncatewords:10 }}</td>
                        <td><span class="badge bg-success">{{ a.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No appointments booked yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q10_service_directory', 'Q10: Local Service Directory', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q8()
    build_q9()
    build_q10()
    print("Q8, Q9, Q10 built successfully.")
