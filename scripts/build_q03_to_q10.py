from generate_q03_to_q31 import build_app

def run():
    # -------------------------------------------------------------
    # Q3: Hostel Room Request System
    # -------------------------------------------------------------
    q3_models = '''from django.db import models
from django.contrib.auth.models import User

class RoomType(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.IntegerField(default=2)
    fee_per_semester = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    amenities = models.CharField(max_length=200, default='Attached Washroom, WiFi, Study Desk')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"

class RoomRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending Warden Review'),
        ('Approved', 'Approved by Warden'),
        ('Rejected', 'Rejected'),
    ]
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hostel_requests')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name='requests')
    semester = models.CharField(max_length=20, default='Fall 2026')
    student_roll = models.CharField(max_length=30)
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    warden_remarks = models.TextField(blank=True, default='')

    def __str__(self):
        return f"Req #{self.id} - {self.student.username} ({self.room_type.name})"
'''

    q3_forms = '''from django import forms
from .models import RoomRequest

class RoomRequestForm(forms.ModelForm):
    class Meta:
        model = RoomRequest
        fields = ['room_type', 'student_roll', 'semester', 'warden_remarks']
        labels = {
            'warden_remarks': 'Special Accommodation Notes / Health Needs',
        }
        widgets = {
            'room_type': forms.Select(attrs={'class': 'form-select'}),
            'student_roll': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 12405678'}),
            'semester': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Spring 2027'}),
            'warden_remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Any dietary/medical notes...'}),
        }

    def clean_student_roll(self):
        roll = self.cleaned_data.get('student_roll', '').strip()
        if len(roll) < 4:
            raise forms.ValidationError("Please provide a valid Student Roll Number.")
        return roll
'''

    q3_views = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import RoomType, RoomRequest
from .forms import RoomRequestForm

def room_type_list(request):
    rooms = RoomType.objects.all()
    return render(request, 'q03_hostel_room/list.html', {'rooms': rooms})

def room_type_detail(request, pk):
    try:
        room = get_object_or_404(RoomType, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Room Type #{pk} does not exist in the hostel inventory."}, status=404)
    return render(request, 'q03_hostel_room/detail.html', {'room': room})

@login_required
def submit_request(request, room_pk=None):
    initial = {}
    if room_pk:
        initial['room_type'] = get_object_or_404(RoomType, pk=room_pk)
    if request.method == 'POST':
        form = RoomRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.student = request.user
            req.save()
            messages.success(request, f"Accommodation request for {req.room_type.name} submitted successfully!")
            return redirect('q03_hostel_room:my_requests')
        else:
            messages.error(request, "Validation error: Check form fields.")
    else:
        form = RoomRequestForm(initial=initial)
    return render(request, 'q03_hostel_room/form.html', {'form': form, 'title': 'Hostel Room Booking Request'})

@login_required
def my_requests(request):
    requests = RoomRequest.objects.filter(student=request.user).select_related('room_type').order_by('-request_date')
    return render(request, 'q03_hostel_room/history.html', {'requests': requests})

@login_required
def warden_dashboard(request):
    # Warden group permission workflow
    is_warden = request.user.groups.filter(name='Warden').exists() or request.user.is_staff or request.user.is_superuser
    if not is_warden:
        return HttpResponseForbidden("Access Denied: Only users in the 'Warden' group can review hostel requests.")
    all_requests = RoomRequest.objects.all().select_related('student', 'room_type').order_by('-request_date')
    return render(request, 'q03_hostel_room/warden.html', {'requests': all_requests})

@login_required
def update_status(request, pk, new_status):
    is_warden = request.user.groups.filter(name='Warden').exists() or request.user.is_staff
    if not is_warden:
        return HttpResponseForbidden("Unauthorized.")
    req = get_object_or_404(RoomRequest, pk=pk)
    if new_status in ['Approved', 'Rejected', 'Pending']:
        req.status = new_status
        req.save()
        messages.info(request, f"Request #{pk} marked as {new_status}.")
    return redirect('q03_hostel_room:warden_dashboard')
'''

    q3_urls = '''from django.urls import path
from . import views

app_name = 'q03_hostel_room'

urlpatterns = [
    path('', views.room_type_list, name='list'),
    path('room/<int:pk>/', views.room_type_detail, name='detail'),
    path('request/new/', views.submit_request, name='submit_request'),
    path('request/new/<int:room_pk>/', views.submit_request, name='submit_room_request'),
    path('my/', views.my_requests, name='my_requests'),
    path('warden/', views.warden_dashboard, name='warden_dashboard'),
    path('request/<int:pk>/<str:new_status>/', views.update_status, name='update_status'),
]
'''

    q3_admin = '''from django.contrib import admin
from .models import RoomType, RoomRequest

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'capacity', 'fee_per_semester', 'is_available')
    list_filter = ('capacity', 'is_available')
    search_fields = ('name', 'description')

@admin.register(RoomRequest)
class RoomRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'room_type', 'semester', 'status', 'request_date')
    list_filter = ('status', 'semester', 'request_date')
    search_fields = ('student__username', 'student_roll', 'room_type__name')
'''

    q3_tmpl_list = '''{% extends 'base.html' %}
{% block title %}Q3 - Hostel Room Types{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q3</span>
            <h3 class="fw-bold mb-0">Hostel Accommodation System</h3>
            <p class="text-muted small mb-0">Browse room types and apply for hostel room allocation.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q03_hostel_room:my_requests' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-clock-history"></i> My Requests</a>
            <a href="{% url 'q03_hostel_room:warden_dashboard' %}" class="btn btn-warning btn-sm"><i class="bi bi-shield-lock"></i> Warden Desk</a>
            <a href="{% url 'q03_hostel_room:submit_request' %}" class="btn btn-primary btn-sm"><i class="bi bi-door-open"></i> Request Room</a>
        </div>
    </div>
    <div class="row g-4">
        {% for r in rooms %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary-subtle text-primary border">{{ r.capacity }}-Bed Sharing</span>
                    <span class="badge bg-success">Rs. {{ r.fee_per_semester }} / sem</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ r.name }}</h5>
                    <p class="text-muted small">{{ r.description }}</p>
                    <div class="small text-secondary mb-2"><i class="bi bi-stars text-warning"></i> {{ r.amenities }}</div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q03_hostel_room:detail' pk=r.pk %}" class="btn btn-outline-primary btn-sm"><i class="bi bi-info-circle"></i> Details</a>
                    <a href="{% url 'q03_hostel_room:submit_room_request' room_pk=r.pk %}" class="btn btn-primary btn-sm"><i class="bi bi-arrow-right"></i> Select Room</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No hostel room types configured.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
'''

    q3_tmpl_detail = '''{% extends 'base.html' %}
{% block title %}Q3 - {{ room.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0">{{ room.name }}</h5>
                </div>
                <div class="card-body p-4">
                    <p class="text-muted">{{ room.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Bed Capacity:</strong> <span>{{ room.capacity }} Student(s)</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Semester Fee:</strong> <span class="fw-bold text-success">Rs. {{ room.fee_per_semester }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Amenities:</strong> <span>{{ room.amenities }}</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q03_hostel_room:list' %}" class="btn btn-outline-secondary"><i class="bi bi-arrow-left"></i> Back</a>
                        <a href="{% url 'q03_hostel_room:submit_room_request' room_pk=room.pk %}" class="btn btn-primary"><i class="bi bi-door-open"></i> Request This Room</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''

    q3_tmpl_form = '''{% extends 'base.html' %}
{% block title %}Q3 - Request Room{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-building-add me-2"></i>{{ title }}</h5>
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
                            <a href="{% url 'q03_hostel_room:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary"><i class="bi bi-send-check"></i> Submit Room Request</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''

    q3_tmpl_history = '''{% extends 'base.html' %}
{% block title %}Q3 - My Room Requests{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Hostel Room Requests</h3>
        <a href="{% url 'q03_hostel_room:submit_request' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus"></i> New Request</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Req #</th>
                        <th>Room Type</th>
                        <th>Roll No</th>
                        <th>Semester</th>
                        <th>Status</th>
                        <th>Date</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in requests %}
                    <tr>
                        <td>#{{ r.id }}</td>
                        <td class="fw-bold">{{ r.room_type.name }}</td>
                        <td>{{ r.student_roll }}</td>
                        <td>{{ r.semester }}</td>
                        <td>
                            {% if r.status == 'Approved' %}<span class="badge bg-success">Approved</span>
                            {% elif r.status == 'Rejected' %}<span class="badge bg-danger">Rejected</span>
                            {% else %}<span class="badge bg-warning text-dark">Pending Warden Review</span>{% endif %}
                        </td>
                        <td class="small text-muted">{{ r.request_date|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No room requests found for your account.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''

    q3_tmpl_warden = '''{% extends 'base.html' %}
{% block title %}Q3 - Warden Review Dashboard{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Hostel Warden Review Desk</h3>
            <p class="text-muted small mb-0">Demonstrating Group Permission Workflow: Accessible by Warden / Staff.</p>
        </div>
        <a href="{% url 'q03_hostel_room:list' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-arrow-left"></i> Room Types</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>ID</th>
                        <th>Student</th>
                        <th>Roll No</th>
                        <th>Room Type Requested</th>
                        <th>Status</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in requests %}
                    <tr>
                        <td>#{{ r.id }}</td>
                        <td class="fw-bold">{{ r.student.username }}</td>
                        <td>{{ r.student_roll }}</td>
                        <td>{{ r.room_type.name }}</td>
                        <td>
                            {% if r.status == 'Approved' %}<span class="badge bg-success">Approved</span>
                            {% elif r.status == 'Rejected' %}<span class="badge bg-danger">Rejected</span>
                            {% else %}<span class="badge bg-warning text-dark">Pending</span>{% endif %}
                        </td>
                        <td>
                            <div class="btn-group btn-group-sm">
                                <a href="{% url 'q03_hostel_room:update_status' pk=r.pk new_status='Approved' %}" class="btn btn-outline-success">Approve</a>
                                <a href="{% url 'q03_hostel_room:update_status' pk=r.pk new_status='Rejected' %}" class="btn btn-outline-danger">Reject</a>
                            </div>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No pending student requests.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''

    build_app(
        'q03_hostel_room',
        'Q3: Hostel Room Request System',
        q3_models, q3_forms, q3_views, q3_urls, q3_admin,
        {
            'list.html': q3_tmpl_list,
            'detail.html': q3_tmpl_detail,
            'form.html': q3_tmpl_form,
            'history.html': q3_tmpl_history,
            'warden.html': q3_tmpl_warden,
        }
    )

    # -------------------------------------------------------------
    # Q4: Workshop Registration Portal
    # -------------------------------------------------------------
    q4_models = '''from django.db import models
from django.contrib.auth.models import User
import uuid

class Workshop(models.Model):
    title = models.CharField(max_length=150)
    speaker = models.CharField(max_length=100)
    date = models.DateField()
    venue = models.CharField(max_length=150)
    capacity = models.IntegerField(default=50)
    fee = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} by {self.speaker}"

    @property
    def registered_count(self):
        return self.registrations.count()

    @property
    def seats_left(self):
        return max(0, self.capacity - self.registered_count)

class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workshop_registrations')
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name='registrations')
    phone = models.CharField(max_length=15)
    confirmation_code = models.CharField(max_length=20, unique=True, blank=True)
    registered_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.confirmation_code:
            self.confirmation_code = f"WS-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} -> {self.workshop.title}"
'''

    q4_forms = '''from django import forms
from .models import Registration

class WorkshopRegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['phone']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your contact number'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if len(phone) < 8:
            raise forms.ValidationError("Please provide a valid phone number.")
        return phone
'''

    q4_views = '''from django.shortcuts import render, redirect, get_object_or_404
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
'''

    q4_urls = '''from django.urls import path
from . import views

app_name = 'q04_workshop'

urlpatterns = [
    path('', views.workshop_list, name='list'),
    path('workshop/<int:pk>/', views.workshop_detail, name='detail'),
    path('workshop/<int:pk>/register/', views.register_workshop, name='register'),
    path('my/', views.my_history, name='my_history'),
]
'''

    q4_admin = '''from django.contrib import admin
from .models import Workshop, Registration

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'speaker', 'date', 'venue', 'capacity')
    search_fields = ('title', 'speaker', 'venue')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('confirmation_code', 'workshop', 'user', 'phone', 'registered_at')
    search_fields = ('confirmation_code', 'user__username', 'workshop__title')
'''

    q4_tmpl_list = '''{% extends 'base.html' %}
{% block title %}Q4 - Workshops{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q4</span>
            <h3 class="fw-bold mb-0">Workshop Registration Portal</h3>
            <p class="text-muted small mb-0">Upcoming technical workshops, seminars and hands-on bootcamps.</p>
        </div>
        <a href="{% url 'q04_workshop:my_history' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-ticket-perforated"></i> My Registrations</a>
    </div>

    <div class="row g-4">
        {% for w in workshops %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ w.date }}</span>
                    <span class="badge {% if w.seats_left > 0 %}bg-success{% else %}bg-danger{% endif %}">{{ w.seats_left }} Seats Left</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ w.title }}</h5>
                    <p class="card-subtitle text-muted small mb-2"><i class="bi bi-person-fill"></i> Speaker: {{ w.speaker }}</p>
                    <p class="text-secondary small">{{ w.description|truncatewords:15 }}</p>
                    <div class="small text-muted"><i class="bi bi-geo-alt"></i> {{ w.venue }}</div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q04_workshop:detail' pk=w.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q04_workshop:register' pk=w.pk %}" class="btn btn-primary btn-sm">Register</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No workshops currently scheduled.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
'''

    q4_tmpl_detail = '''{% extends 'base.html' %}
{% block title %}Q4 - {{ workshop.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3">
                    <h5 class="mb-0">{{ workshop.title }}</h5>
                </div>
                <div class="card-body p-4">
                    <p class="text-muted">{{ workshop.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Speaker:</strong> <span>{{ workshop.speaker }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Date:</strong> <span>{{ workshop.date }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Venue:</strong> <span>{{ workshop.venue }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Capacity:</strong> <span>{{ workshop.capacity }} Seats</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Seats Available:</strong> <span class="badge bg-success">{{ workshop.seats_left }} Left</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q04_workshop:list' %}" class="btn btn-outline-secondary">Back to List</a>
                        {% if user_registered %}
                            <span class="badge bg-success fs-6 align-self-center"><i class="bi bi-check-circle"></i> Already Registered</span>
                        {% else %}
                            <a href="{% url 'q04_workshop:register' pk=workshop.pk %}" class="btn btn-primary"><i class="bi bi-pencil-square"></i> Register for Session</a>
                        {% endif %}
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''

    q4_tmpl_form = '''{% extends 'base.html' %}
{% block title %}Q4 - Register for {{ workshop.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0">Register: {{ workshop.title }}</h5>
                </div>
                <div class="card-body p-4">
                    <div class="alert alert-info py-2 small mb-3">
                        <i class="bi bi-info-circle"></i> Speaker: <strong>{{ workshop.speaker }}</strong> | Venue: <strong>{{ workshop.venue }}</strong>
                    </div>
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
                            <a href="{% url 'q04_workshop:detail' pk=workshop.pk %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Confirm Registration</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''

    q4_tmpl_history = '''{% extends 'base.html' %}
{% block title %}Q4 - My Workshop Passes{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-ticket-detailed text-primary me-2"></i>My Workshop Registrations</h3>
        <a href="{% url 'q04_workshop:list' %}" class="btn btn-primary btn-sm">Explore More Workshops</a>
    </div>

    {% if last_code %}
        <div class="alert alert-success d-flex align-items-center gap-2 mb-4">
            <i class="bi bi-check2-circle fs-4"></i>
            <div>
                <strong>Session State Saved:</strong> Your latest confirmation code is <code>{{ last_code }}</code>.
            </div>
        </div>
    {% endif %}

    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Pass Code</th>
                        <th>Workshop Title</th>
                        <th>Speaker</th>
                        <th>Date & Venue</th>
                        <th>Registered Phone</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in registrations %}
                    <tr>
                        <td class="font-monospace fw-bold text-primary">{{ r.confirmation_code }}</td>
                        <td class="fw-bold">{{ r.workshop.title }}</td>
                        <td>{{ r.workshop.speaker }}</td>
                        <td>{{ r.workshop.date }} ({{ r.workshop.venue }})</td>
                        <td>{{ r.phone }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">You have not registered for any workshops yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''

    build_app(
        'q04_workshop',
        'Q4: Workshop Registration Portal',
        q4_models, q4_forms, q4_views, q4_urls, q4_admin,
        {
            'list.html': q4_tmpl_list,
            'detail.html': q4_tmpl_detail,
            'form.html': q4_tmpl_form,
            'history.html': q4_tmpl_history,
        }
    )

    print("Batch Q3 and Q4 built.")

if __name__ == '__main__':
    run()
