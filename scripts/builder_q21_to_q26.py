from generate_q03_to_q31 import build_app

def build_q21():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Classroom(models.Model):
    room_number = models.CharField(max_length=20, unique=True)
    building = models.CharField(max_length=100)
    seating_capacity = models.IntegerField(default=40)
    has_projector = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room_number} ({self.building})"

class RoomBooking(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='room_bookings')
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateField()
    start_time = models.CharField(max_length=20, default='10:00 AM')
    end_time = models.CharField(max_length=20, default='12:00 PM')
    purpose = models.CharField(max_length=200, default='Group Study Session')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.classroom.room_number} by {self.user.username} on {self.booking_date}"
'''
    f = '''from django import forms
from .models import RoomBooking

class RoomBookingForm(forms.ModelForm):
    class Meta:
        model = RoomBooking
        fields = ['classroom', 'booking_date', 'start_time', 'end_time', 'purpose']
        widgets = {
            'classroom': forms.Select(attrs={'class': 'form-select'}),
            'booking_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 02:00 PM'}),
            'end_time': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 04:00 PM'}),
            'purpose': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Study group / Project discussion'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Classroom, RoomBooking
from .forms import RoomBookingForm

def classroom_list(request):
    rooms = Classroom.objects.filter(is_active=True).order_by('room_number')
    return render(request, 'q21_classroom_booking/list.html', {'rooms': rooms})

def classroom_detail(request, pk):
    try:
        room = get_object_or_404(Classroom, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Classroom #{pk} was not found."}, status=404)
    return render(request, 'q21_classroom_booking/detail.html', {'room': room})

@login_required
def book_room(request, pk=None):
    initial = {}
    if pk:
        initial['classroom'] = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        form = RoomBookingForm(request.POST)
        if form.is_valid():
            b = form.save(commit=False)
            b.user = request.user
            b.save()
            messages.success(request, f"Classroom request for {b.classroom.room_number} submitted!")
            return redirect('q21_classroom_booking:my_bookings')
    else:
        form = RoomBookingForm(initial=initial)
    return render(request, 'q21_classroom_booking/form.html', {'form': form, 'title': 'Request Study Room Booking'})

@login_required
def my_bookings(request):
    bookings = RoomBooking.objects.filter(user=request.user).select_related('classroom').order_by('-booking_date')
    return render(request, 'q21_classroom_booking/history.html', {'bookings': bookings})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q21_classroom_booking'

urlpatterns = [
    path('', views.classroom_list, name='list'),
    path('room/<int:pk>/', views.classroom_detail, name='detail'),
    path('book/', views.book_room, name='book'),
    path('book/<int:pk>/', views.book_room, name='book_room'),
    path('my/', views.my_bookings, name='my_bookings'),
]
'''
    a = '''from django.contrib import admin
from .models import Classroom, RoomBooking

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'building', 'seating_capacity', 'has_projector')

@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ('classroom', 'user', 'booking_date', 'start_time', 'end_time', 'status')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q21 - Classroom Booking{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q21</span>
            <h3 class="fw-bold mb-0">Classroom Resource Booking</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q21_classroom_booking:my_bookings' %}" class="btn btn-outline-secondary btn-sm">My Bookings</a>
            <a href="{% url 'q21_classroom_booking:book' %}" class="btn btn-primary btn-sm">Request Room</a>
        </div>
    </div>
    <div class="row g-4">
        {% for r in rooms %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ r.room_number }}</span>
                    <span class="badge bg-light text-muted border">{{ r.seating_capacity }} Seats</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ r.building }}</h5>
                    <p class="small text-muted mb-2">Projector: {% if r.has_projector %}<span class="text-success">Available</span>{% else %}No{% endif %}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q21_classroom_booking:detail' pk=r.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q21_classroom_booking:book_room' pk=r.pk %}" class="btn btn-primary btn-sm">Book Room</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No classrooms listed.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q21 - {{ room.room_number }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">Classroom {{ room.room_number }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Building:</strong> <span>{{ room.building }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Seating:</strong> <span>{{ room.seating_capacity }} Seats</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Projector:</strong> <span>{% if room.has_projector %}Yes{% else %}No{% endif %}</span></li>
                    </ul>
                    <a href="{% url 'q21_classroom_booking:book_room' pk=room.pk %}" class="btn btn-primary w-100">Request This Room</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q21 - Book Classroom{% endblock %}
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
                            <a href="{% url 'q21_classroom_booking:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Booking</button>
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
{% block title %}Q21 - My Bookings{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Classroom Bookings</h3>
        <a href="{% url 'q21_classroom_booking:list' %}" class="btn btn-primary btn-sm">Find Classrooms</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Classroom</th><th>Date</th><th>Timing</th><th>Purpose</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for b in bookings %}
                    <tr>
                        <td class="fw-bold">{{ b.classroom.room_number }}</td>
                        <td>{{ b.booking_date }}</td>
                        <td>{{ b.start_time }} - {{ b.end_time }}</td>
                        <td>{{ b.purpose }}</td>
                        <td><span class="badge bg-secondary">{{ b.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No room bookings submitted.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q21_classroom_booking', 'Q21: Classroom Resource Booking', m, f, v, u, a, tmpl)

def build_q22():
    m = '''from django.db import models
from django.contrib.auth.models import User

class CollectionSchedule(models.Model):
    area_name = models.CharField(max_length=100)
    collection_day = models.CharField(max_length=50)
    waste_type = models.CharField(max_length=100)
    instructions = models.TextField()

    def __str__(self):
        return f"{self.area_name} ({self.waste_type} on {self.collection_day})"

class PickupRequest(models.Model):
    STATUS_CHOICES = [('Scheduled', 'Scheduled'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')]
    resident = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pickup_requests')
    schedule = models.ForeignKey(CollectionSchedule, on_delete=models.CASCADE, related_name='requests')
    pickup_address = models.CharField(max_length=200)
    approximate_weight_kg = models.IntegerField(default=10)
    requested_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Scheduled')

    def __str__(self):
        return f"{self.resident.username} - {self.pickup_address} ({self.requested_date})"
'''
    f = '''from django import forms
from .models import PickupRequest

class PickupRequestForm(forms.ModelForm):
    class Meta:
        model = PickupRequest
        fields = ['schedule', 'pickup_address', 'approximate_weight_kg', 'requested_date']
        widgets = {
            'schedule': forms.Select(attrs={'class': 'form-select'}),
            'pickup_address': forms.TextInput(attrs={'class': 'form-control'}),
            'approximate_weight_kg': forms.NumberInput(attrs={'class': 'form-control'}),
            'requested_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import CollectionSchedule, PickupRequest
from .forms import PickupRequestForm

def schedule_list(request):
    schedules = CollectionSchedule.objects.all().order_by('area_name')
    return render(request, 'q22_recycling_request/list.html', {'schedules': schedules})

def schedule_detail(request, pk):
    try:
        schedule = get_object_or_404(CollectionSchedule, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Schedule #{pk} not found."}, status=404)
    return render(request, 'q22_recycling_request/detail.html', {'schedule': schedule})

@login_required
def request_pickup(request, pk=None):
    initial = {}
    if pk:
        initial['schedule'] = get_object_or_404(CollectionSchedule, pk=pk)
    if request.method == 'POST':
        form = PickupRequestForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.resident = request.user
            p.save()
            messages.success(request, f"Pickup request for {p.requested_date} scheduled!")
            return redirect('q22_recycling_request:my_requests')
    else:
        form = PickupRequestForm(initial=initial)
    return render(request, 'q22_recycling_request/form.html', {'form': form, 'title': 'Request Recycling Pickup'})

@login_required
def my_requests(request):
    # Residents see only their own requests
    requests = PickupRequest.objects.filter(resident=request.user).select_related('schedule').order_by('-requested_date')
    return render(request, 'q22_recycling_request/history.html', {'requests': requests})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q22_recycling_request'

urlpatterns = [
    path('', views.schedule_list, name='list'),
    path('schedule/<int:pk>/', views.schedule_detail, name='detail'),
    path('request/', views.request_pickup, name='request'),
    path('request/<int:pk>/', views.request_pickup, name='request_schedule'),
    path('my/', views.my_requests, name='my_requests'),
]
'''
    a = '''from django.contrib import admin
from .models import CollectionSchedule, PickupRequest

@admin.register(CollectionSchedule)
class CollectionScheduleAdmin(admin.ModelAdmin):
    list_display = ('area_name', 'collection_day', 'waste_type')

@admin.register(PickupRequest)
class PickupRequestAdmin(admin.ModelAdmin):
    list_display = ('resident', 'schedule', 'pickup_address', 'requested_date', 'status')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q22 - Recycling Schedules{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-success">Q22</span>
            <h3 class="fw-bold mb-0">Community Recycling Schedules</h3>
            <p class="text-muted small mb-0">Residents see only their own pickup requests.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q22_recycling_request:my_requests' %}" class="btn btn-outline-secondary btn-sm">My Pickups</a>
            <a href="{% url 'q22_recycling_request:request' %}" class="btn btn-success btn-sm">Request Pickup</a>
        </div>
    </div>
    <div class="row g-4">
        {% for s in schedules %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-success">{{ s.collection_day }}</span>
                    <span class="badge bg-light text-muted border">{{ s.waste_type }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ s.area_name }}</h5>
                    <p class="small text-secondary">{{ s.instructions }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q22_recycling_request:detail' pk=s.pk %}" class="btn btn-outline-success btn-sm">Details</a>
                    <a href="{% url 'q22_recycling_request:request_schedule' pk=s.pk %}" class="btn btn-success btn-sm">Request Pickup</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No recycling schedules found.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q22 - {{ schedule.area_name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white py-3"><h5 class="mb-0">{{ schedule.area_name }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ schedule.instructions }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Collection Day:</strong> <span>{{ schedule.collection_day }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Waste Category:</strong> <span>{{ schedule.waste_type }}</span></li>
                    </ul>
                    <a href="{% url 'q22_recycling_request:request_schedule' pk=schedule.pk %}" class="btn btn-success w-100">Schedule Special Pickup</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q22 - Schedule Pickup{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white py-3"><h5 class="mb-0">{{ title }}</h5></div>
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
                            <a href="{% url 'q22_recycling_request:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-success">Schedule Pickup</button>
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
{% block title %}Q22 - My Pickup Requests{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Special Pickup Requests</h3>
        <a href="{% url 'q22_recycling_request:list' %}" class="btn btn-success btn-sm">Schedules</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Area / Type</th><th>Address</th><th>Est. Weight</th><th>Pickup Date</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for r in requests %}
                    <tr>
                        <td class="fw-bold">{{ r.schedule.area_name }} ({{ r.schedule.waste_type }})</td>
                        <td>{{ r.pickup_address }}</td>
                        <td>{{ r.approximate_weight_kg }} kg</td>
                        <td>{{ r.requested_date }}</td>
                        <td><span class="badge bg-secondary">{{ r.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No pickup requests scheduled.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q22_recycling_request', 'Q22: Recycling Collection Requests', m, f, v, u, a, tmpl)

def build_q23():
    m = '''from django.db import models
from django.contrib.auth.models import User

class VocabularyEntry(models.Model):
    LEVEL_CHOICES = [('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'), ('Advanced', 'Advanced')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vocab_entries')
    word = models.CharField(max_length=100)
    part_of_speech = models.CharField(max_length=50, default='Noun')
    meaning = models.TextField()
    example_sentence = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='Intermediate')
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.word} ({self.part_of_speech})"
'''
    f = '''from django import forms
from .models import VocabularyEntry

class VocabularyEntryForm(forms.ModelForm):
    class Meta:
        model = VocabularyEntry
        fields = ['word', 'part_of_speech', 'level', 'meaning', 'example_sentence']
        widgets = {
            'word': forms.TextInput(attrs={'class': 'form-control'}),
            'part_of_speech': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Verb, Noun, Adjective...'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'meaning': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'example_sentence': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import VocabularyEntry
from .forms import VocabularyEntryForm

@login_required
def journal_list(request):
    # Cookie / Session preference for learning level
    cookie_level = request.COOKIES.get('q23_level', '')
    selected_level = request.GET.get('level', cookie_level)

    entries = VocabularyEntry.objects.filter(user=request.user).order_by('-date_added')
    if selected_level and selected_level != 'All':
        entries = entries.filter(level=selected_level)

    response = render(request, 'q23_language_journal/list.html', {
        'entries': entries,
        'selected_level': selected_level,
    })
    if selected_level:
        response.set_cookie('q23_level', selected_level, max_age=86400)
    return response

@login_required
def journal_detail(request, pk):
    try:
        entry = get_object_or_404(VocabularyEntry, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Vocabulary entry #{pk} was not found."}, status=404)
    if entry.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("Access Denied: You cannot view others' private journals.")
    return render(request, 'q23_language_journal/detail.html', {'entry': entry})

@login_required
def add_entry(request):
    if request.method == 'POST':
        form = VocabularyEntryForm(request.POST)
        if form.is_valid():
            e = form.save(commit=False)
            e.user = request.user
            e.save()
            messages.success(request, f"Word '{e.word}' added to your vocabulary journal!")
            return redirect('q23_language_journal:list')
    else:
        form = VocabularyEntryForm()
    return render(request, 'q23_language_journal/form.html', {'form': form, 'title': 'Add New Vocabulary Word'})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q23_language_journal'

urlpatterns = [
    path('', views.journal_list, name='list'),
    path('word/<int:pk>/', views.journal_detail, name='detail'),
    path('new/', views.add_entry, name='new'),
]
'''
    a = '''from django.contrib import admin
from .models import VocabularyEntry

@admin.register(VocabularyEntry)
class VocabularyEntryAdmin(admin.ModelAdmin):
    list_display = ('word', 'part_of_speech', 'level', 'user', 'date_added')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q23 - Language Learning Journal{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q23</span>
            <h3 class="fw-bold mb-0">Personal Vocabulary Journal</h3>
            <p class="text-muted small mb-0">User sees only their own entries (Cookie remembers level preference).</p>
        </div>
        <a href="{% url 'q23_language_journal:new' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus"></i> Add Word</a>
    </div>
    <!-- Level Filters -->
    <div class="d-flex gap-2 mb-3">
        <a href="{% url 'q23_language_journal:list' %}?level=All" class="btn btn-sm {% if not selected_level or selected_level == 'All' %}btn-primary{% else %}btn-outline-secondary{% endif %}">All</a>
        <a href="{% url 'q23_language_journal:list' %}?level=Beginner" class="btn btn-sm {% if selected_level == 'Beginner' %}btn-primary{% else %}btn-outline-secondary{% endif %}">Beginner</a>
        <a href="{% url 'q23_language_journal:list' %}?level=Intermediate" class="btn btn-sm {% if selected_level == 'Intermediate' %}btn-primary{% else %}btn-outline-secondary{% endif %}">Intermediate</a>
        <a href="{% url 'q23_language_journal:list' %}?level=Advanced" class="btn btn-sm {% if selected_level == 'Advanced' %}btn-primary{% else %}btn-outline-secondary{% endif %}">Advanced</a>
    </div>
    <div class="row g-4">
        {% for e in entries %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ e.part_of_speech }}</span>
                    <span class="badge bg-primary-subtle text-primary">{{ e.level }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ e.word }}</h5>
                    <p class="small text-secondary mb-2">{{ e.meaning }}</p>
                    <p class="small text-muted fst-italic">"{{ e.example_sentence }}"</p>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q23_language_journal:detail' pk=e.pk %}" class="btn btn-outline-primary btn-sm">Full Card</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No words in this journal level yet.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q23 - {{ entry.word }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ entry.word }} ({{ entry.part_of_speech }})</h5></div>
                <div class="card-body p-4">
                    <h6 class="text-muted fw-bold small">DEFINITION</h6>
                    <p>{{ entry.meaning }}</p>
                    <h6 class="text-muted fw-bold small">EXAMPLE USAGE</h6>
                    <blockquote class="blockquote fs-6 text-muted">"{{ entry.example_sentence }}"</blockquote>
                    <hr>
                    <div class="d-flex justify-content-between align-items-center">
                        <span class="badge bg-secondary">{{ entry.level }} Level</span>
                        <a href="{% url 'q23_language_journal:list' %}" class="btn btn-outline-secondary btn-sm">Back to Journal</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q23 - Add Word{% endblock %}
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
                            <a href="{% url 'q23_language_journal:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Save to Journal</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q23_language_journal', 'Q23: Language Learning Journal', m, f, v, u, a, tmpl)

def build_q24():
    m = '''from django.db import models
from django.contrib.auth.models import User

class CommunityEvent(models.Model):
    title = models.CharField(max_length=150)
    event_date = models.DateField()
    location = models.CharField(max_length=150)
    required_volunteers = models.IntegerField(default=10)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.event_date})"

class VolunteerSignup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='event_signups')
    event = models.ForeignKey(CommunityEvent, on_delete=models.CASCADE, related_name='signups')
    preferred_task = models.CharField(max_length=100, default='General Coordination')
    phone_number = models.CharField(max_length=20)
    signed_up_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} for {self.event.title}"
'''
    f = '''from django import forms
from .models import VolunteerSignup

class VolunteerSignupForm(forms.ModelForm):
    class Meta:
        model = VolunteerSignup
        fields = ['event', 'preferred_task', 'phone_number']
        widgets = {
            'event': forms.Select(attrs={'class': 'form-select'}),
            'preferred_task': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Registration Desk, Refreshments'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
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
'''
    u = '''from django.urls import path
from . import views

app_name = 'q24_community_event'

urlpatterns = [
    path('', views.event_list, name='list'),
    path('event/<int:pk>/', views.event_detail, name='detail'),
    path('signup/', views.signup_event, name='signup'),
    path('signup/<int:pk>/', views.signup_event, name='signup_event'),
    path('my/', views.my_signups, name='my_signups'),
    path('roster/', views.coordinator_roster, name='roster'),
]
'''
    a = '''from django.contrib import admin
from .models import CommunityEvent, VolunteerSignup

@admin.register(CommunityEvent)
class CommunityEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'location', 'required_volunteers')

@admin.register(VolunteerSignup)
class VolunteerSignupAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'preferred_task', 'phone_number')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q24 - Community Events{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q24</span>
            <h3 class="fw-bold mb-0">Community Event Volunteer Roster</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q24_community_event:roster' %}" class="btn btn-warning btn-sm">Coordinator Roster</a>
            <a href="{% url 'q24_community_event:my_signups' %}" class="btn btn-outline-secondary btn-sm">My Signups</a>
            <a href="{% url 'q24_community_event:signup' %}" class="btn btn-primary btn-sm">Volunteer Now</a>
        </div>
    </div>
    <div class="row g-4">
        {% for e in events %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ e.event_date }}</span>
                    <span class="badge bg-light text-muted border">{{ e.signups.count }}/{{ e.required_volunteers }} Volunteers</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ e.title }}</h5>
                    <p class="small text-muted mb-2"><i class="bi bi-geo-alt"></i> {{ e.location }}</p>
                    <p class="small text-secondary">{{ e.description|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q24_community_event:detail' pk=e.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q24_community_event:signup_event' pk=e.pk %}" class="btn btn-primary btn-sm">Sign Up</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No events scheduled.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q24 - {{ event.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ event.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ event.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Event Date:</strong> <span>{{ event.event_date }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Location:</strong> <span>{{ event.location }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Volunteers Required:</strong> <span>{{ event.required_volunteers }}</span></li>
                    </ul>
                    <a href="{% url 'q24_community_event:signup_event' pk=event.pk %}" class="btn btn-primary w-100">Sign Up to Volunteer</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q24 - Volunteer Signup{% endblock %}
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
                            <a href="{% url 'q24_community_event:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Confirm Signup</button>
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
{% block title %}Q24 - My Event Signups{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Volunteer Commitments</h3>
        <a href="{% url 'q24_community_event:list' %}" class="btn btn-primary btn-sm">Community Events</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Event</th><th>Date</th><th>Location</th><th>Preferred Task</th></tr>
                </thead>
                <tbody>
                    {% for s in signups %}
                    <tr>
                        <td class="fw-bold">{{ s.event.title }}</td>
                        <td>{{ s.event.event_date }}</td>
                        <td>{{ s.event.location }}</td>
                        <td>{{ s.preferred_task }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">No volunteer signups found.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'roster.html': '''{% extends 'base.html' %}
{% block title %}Q24 - Coordinator Roster{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Event Coordinator Master Roster</h3>
        <a href="{% url 'q24_community_event:list' %}" class="btn btn-outline-secondary btn-sm">Events View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Volunteer</th><th>Event</th><th>Task</th><th>Phone</th></tr>
                </thead>
                <tbody>
                    {% for s in signups %}
                    <tr>
                        <td class="fw-bold">{{ s.user.username }}</td>
                        <td>{{ s.event.title }}</td>
                        <td>{{ s.preferred_task }}</td>
                        <td>{{ s.phone_number }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">No volunteer registrations logged.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q24_community_event', 'Q24: Community Event Volunteer Roster', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q21()
    build_q22()
    build_q23()
    build_q24()
    print("Q21 - Q24 built.")
