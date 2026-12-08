from generate_q03_to_q31 import build_app

def build_q17():
    m = '''from django.db import models
from django.contrib.auth.models import User

class ArtistProfile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    country = models.CharField(max_length=100, default='India')

    def __str__(self):
        return self.name

class Artwork(models.Model):
    artist = models.ForeignKey(ArtistProfile, on_delete=models.CASCADE, related_name='artworks')
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    medium = models.CharField(max_length=100)
    year = models.IntegerField(default=2024)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} by {self.artist.name}"
'''
    f = '''from django import forms
from .models import Artwork

class ArtworkForm(forms.ModelForm):
    class Meta:
        model = Artwork
        fields = ['artist', 'title', 'medium', 'year', 'price', 'description']
        widgets = {
            'artist': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'medium': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Oil on Canvas, Acrylic, etc.'}),
            'year': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ArtistProfile, Artwork
from .forms import ArtworkForm

def artwork_list(request):
    artworks = Artwork.objects.filter(is_approved=True).select_related('artist')
    return render(request, 'q17_art_gallery/list.html', {'artworks': artworks})

def artwork_detail(request, pk):
    try:
        artwork = get_object_or_404(Artwork, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Artwork #{pk} not found."}, status=404)
    return render(request, 'q17_art_gallery/detail.html', {'artwork': artwork})

@login_required
def submit_artwork(request):
    if request.method == 'POST':
        form = ArtworkForm(request.POST)
        if form.is_valid():
            art = form.save(commit=False)
            art.submitted_by = request.user
            art.save()
            messages.success(request, f"Artwork '{art.title}' submitted for Editor review!")
            return redirect('q17_art_gallery:list')
    else:
        form = ArtworkForm()
    return render(request, 'q17_art_gallery/form.html', {'form': form, 'title': 'Submit Artwork for Review'})

@login_required
def editor_desk(request):
    # Editor group approval
    if not (request.user.groups.filter(name='Editor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Editor group.")
    artworks = Artwork.objects.all().select_related('artist', 'submitted_by')
    return render(request, 'q17_art_gallery/editor.html', {'artworks': artworks})

@login_required
def approve_artwork(request, pk):
    if not (request.user.groups.filter(name='Editor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Editor permission required.")
    art = get_object_or_404(Artwork, pk=pk)
    art.is_approved = True
    art.save()
    messages.success(request, f"Artwork '{art.title}' approved for gallery display!")
    return redirect('q17_art_gallery:editor')
'''
    u = '''from django.urls import path
from . import views

app_name = 'q17_art_gallery'

urlpatterns = [
    path('', views.artwork_list, name='list'),
    path('artwork/<int:pk>/', views.artwork_detail, name='detail'),
    path('submit/', views.submit_artwork, name='submit'),
    path('editor/', views.editor_desk, name='editor'),
    path('artwork/<int:pk>/approve/', views.approve_artwork, name='approve'),
]
'''
    a = '''from django.contrib import admin
from .models import ArtistProfile, Artwork

@admin.register(ArtistProfile)
class ArtistProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')

@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'price', 'is_approved')
    list_filter = ('is_approved',)
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q17 - Art Gallery Catalogue{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q17</span>
            <h3 class="fw-bold mb-0">Art Gallery Catalogue</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q17_art_gallery:editor' %}" class="btn btn-warning btn-sm">Editor Desk</a>
            <a href="{% url 'q17_art_gallery:submit' %}" class="btn btn-primary btn-sm">Submit Artwork</a>
        </div>
    </div>
    <div class="row g-4">
        {% for a in artworks %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white"><span class="badge bg-secondary">{{ a.medium }}</span></div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ a.title }}</h5>
                    <p class="small text-muted mb-1">Artist: {{ a.artist.name }} ({{ a.year }})</p>
                    <p class="small text-secondary">{{ a.description|truncatewords:15 }}</p>
                    <div class="fw-bold text-success">Rs. {{ a.price }}</div>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q17_art_gallery:detail' pk=a.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No approved artworks currently on display.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q17 - {{ artwork.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ artwork.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ artwork.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Artist:</strong> <span>{{ artwork.artist.name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Medium:</strong> <span>{{ artwork.medium }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Year:</strong> <span>{{ artwork.year }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Price:</strong> <span class="fw-bold text-success">Rs. {{ artwork.price }}</span></li>
                    </ul>
                    <a href="{% url 'q17_art_gallery:list' %}" class="btn btn-outline-secondary">Back to Gallery</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q17 - Submit Artwork{% endblock %}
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
                            <a href="{% url 'q17_art_gallery:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit for Review</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'editor.html': '''{% extends 'base.html' %}
{% block title %}Q17 - Editor Approval Panel{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Art Club Editor Review Desk</h3>
        <a href="{% url 'q17_art_gallery:list' %}" class="btn btn-outline-secondary btn-sm">Public Gallery</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Title</th><th>Artist</th><th>Submitter</th><th>Price</th><th>Status</th><th>Action</th></tr>
                </thead>
                <tbody>
                    {% for a in artworks %}
                    <tr>
                        <td class="fw-bold">{{ a.title }}</td>
                        <td>{{ a.artist.name }}</td>
                        <td>{{ a.submitted_by.username }}</td>
                        <td>Rs. {{ a.price }}</td>
                        <td>{% if a.is_approved %}<span class="badge bg-success">Approved</span>{% else %}<span class="badge bg-warning text-dark">Pending</span>{% endif %}</td>
                        <td>
                            {% if not a.is_approved %}
                                <a href="{% url 'q17_art_gallery:approve' pk=a.pk %}" class="btn btn-sm btn-success">Approve</a>
                            {% else %}
                                <span class="text-muted small">Live</span>
                            {% endif %}
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No artworks submitted.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q17_art_gallery', 'Q17: Art Gallery Catalogue', m, f, v, u, a, tmpl)

def build_q18():
    m = '''from django.db import models
from django.contrib.auth.models import User

class ParkingZone(models.Model):
    zone_code = models.CharField(max_length=10, unique=True)
    location_name = models.CharField(max_length=100)
    total_slots = models.IntegerField(default=50)
    available_slots = models.IntegerField(default=50)
    fee_per_month = models.DecimalField(max_digits=6, decimal_places=2, default=500.0)

    def __str__(self):
        return f"{self.zone_code} - {self.location_name}"

class ParkingPassRequest(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]
    employee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='parking_passes')
    zone = models.ForeignKey(ParkingZone, on_delete=models.CASCADE, related_name='requests')
    vehicle_number = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=20, default='4-Wheeler Car')
    duration_months = models.IntegerField(default=6)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pass for {self.vehicle_number} ({self.zone.zone_code})"
'''
    f = '''from django import forms
from .models import ParkingPassRequest

class ParkingPassRequestForm(forms.ModelForm):
    class Meta:
        model = ParkingPassRequest
        fields = ['zone', 'vehicle_number', 'vehicle_type', 'duration_months']
        widgets = {
            'zone': forms.Select(attrs={'class': 'form-select'}),
            'vehicle_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. DL-01-AB-1234'}),
            'vehicle_type': forms.Select(choices=[('2-Wheeler Bike', '2-Wheeler Bike'), ('4-Wheeler Car', '4-Wheeler Car')], attrs={'class': 'form-select'}),
            'duration_months': forms.NumberInput(attrs={'class': 'form-control'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ParkingZone, ParkingPassRequest
from .forms import ParkingPassRequestForm

def zone_list(request):
    zones = ParkingZone.objects.all().order_by('zone_code')
    return render(request, 'q18_parking_pass/list.html', {'zones': zones})

def zone_detail(request, pk):
    try:
        zone = get_object_or_404(ParkingZone, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Parking zone #{pk} not found."}, status=404)
    return render(request, 'q18_parking_pass/detail.html', {'zone': zone})

@login_required
def request_pass(request, pk=None):
    initial = {}
    if pk:
        initial['zone'] = get_object_or_404(ParkingZone, pk=pk)
    if request.method == 'POST':
        form = ParkingPassRequestForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.employee = request.user
            p.save()
            messages.success(request, f"Parking pass request for {p.vehicle_number} submitted to Security!")
            return redirect('q18_parking_pass:my_passes')
    else:
        form = ParkingPassRequestForm(initial=initial)
    return render(request, 'q18_parking_pass/form.html', {'form': form, 'title': 'Request Vehicle Parking Pass'})

@login_required
def my_passes(request):
    passes = ParkingPassRequest.objects.filter(employee=request.user).select_related('zone').order_by('-requested_at')
    return render(request, 'q18_parking_pass/history.html', {'passes': passes})

@login_required
def security_desk(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access limited to Security / Staff.")
    all_passes = ParkingPassRequest.objects.all().select_related('employee', 'zone').order_by('-requested_at')
    return render(request, 'q18_parking_pass/security.html', {'passes': all_passes})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q18_parking_pass'

urlpatterns = [
    path('', views.zone_list, name='list'),
    path('zone/<int:pk>/', views.zone_detail, name='detail'),
    path('request/', views.request_pass, name='request_pass'),
    path('request/<int:pk>/', views.request_pass, name='request_zone_pass'),
    path('my/', views.my_passes, name='my_passes'),
    path('security/', views.security_desk, name='security'),
]
'''
    a = '''from django.contrib import admin
from .models import ParkingZone, ParkingPassRequest

@admin.register(ParkingZone)
class ParkingZoneAdmin(admin.ModelAdmin):
    list_display = ('zone_code', 'location_name', 'available_slots', 'total_slots')

@admin.register(ParkingPassRequest)
class ParkingPassRequestAdmin(admin.ModelAdmin):
    list_display = ('employee', 'zone', 'vehicle_number', 'vehicle_type', 'status')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q18 - Parking Zones{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q18</span>
            <h3 class="fw-bold mb-0">Office Vehicle Parking Passes</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q18_parking_pass:security' %}" class="btn btn-warning btn-sm">Security Desk</a>
            <a href="{% url 'q18_parking_pass:my_passes' %}" class="btn btn-outline-secondary btn-sm">My Passes</a>
            <a href="{% url 'q18_parking_pass:request_pass' %}" class="btn btn-primary btn-sm">Request Pass</a>
        </div>
    </div>
    <div class="row g-4">
        {% for z in zones %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ z.zone_code }}</span>
                    <span class="badge bg-success">{{ z.available_slots }} Slots Free</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ z.location_name }}</h5>
                    <p class="small text-muted mb-2">Total Capacity: {{ z.total_slots }} vehicles</p>
                    <div class="fw-bold text-success">Rs. {{ z.fee_per_month }} / month</div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q18_parking_pass:detail' pk=z.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q18_parking_pass:request_zone_pass' pk=z.pk %}" class="btn btn-primary btn-sm">Request Slot</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No parking zones configured.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q18 - {{ zone.zone_code }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ zone.zone_code }} - {{ zone.location_name }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Available Capacity:</strong> <span>{{ zone.available_slots }} / {{ zone.total_slots }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Pass Fee:</strong> <span class="fw-bold text-success">Rs. {{ zone.fee_per_month }} / month</span></li>
                    </ul>
                    <a href="{% url 'q18_parking_pass:request_zone_pass' pk=zone.pk %}" class="btn btn-primary w-100">Request Pass for this Zone</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q18 - Request Pass{% endblock %}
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
                            <a href="{% url 'q18_parking_pass:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Pass Request</button>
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
{% block title %}Q18 - My Passes{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Parking Passes</h3>
        <a href="{% url 'q18_parking_pass:list' %}" class="btn btn-primary btn-sm">Find Zones</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Zone</th><th>Vehicle Number</th><th>Type</th><th>Duration</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for p in passes %}
                    <tr>
                        <td class="fw-bold">{{ p.zone.zone_code }}</td>
                        <td>{{ p.vehicle_number }}</td>
                        <td>{{ p.vehicle_type }}</td>
                        <td>{{ p.duration_months }} Months</td>
                        <td><span class="badge bg-secondary">{{ p.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No parking passes requested.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'security.html': '''{% extends 'base.html' %}
{% block title %}Q18 - Security Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Security Pass Approval Desk</h3>
        <a href="{% url 'q18_parking_pass:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Employee</th><th>Zone</th><th>Vehicle No</th><th>Type</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for p in passes %}
                    <tr>
                        <td class="fw-bold">{{ p.employee.username }}</td>
                        <td>{{ p.zone.zone_code }}</td>
                        <td>{{ p.vehicle_number }}</td>
                        <td>{{ p.vehicle_type }}</td>
                        <td><span class="badge bg-warning text-dark">{{ p.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No pending pass requests.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q18_parking_pass', 'Q18: Vehicle Parking Pass', m, f, v, u, a, tmpl)

def build_q19():
    m = '''from django.db import models
from django.contrib.auth.models import User
import uuid

class Exhibition(models.Model):
    title = models.CharField(max_length=150)
    curator = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    ticket_price = models.DecimalField(max_digits=6, decimal_places=2, default=100.0)
    description = models.TextField()

    def __str__(self):
        return self.title

class VisitBooking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='museum_bookings')
    exhibition = models.ForeignKey(Exhibition, on_delete=models.CASCADE, related_name='bookings')
    visit_date = models.DateField()
    tickets_count = models.IntegerField(default=1)
    total_amount = models.DecimalField(max_digits=8, decimal_places=2)
    confirmation_token = models.CharField(max_length=30, unique=True, blank=True)
    booked_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.confirmation_token:
            self.confirmation_token = f"MUS-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} -> {self.exhibition.title} ({self.tickets_count} tickets)"
'''
    f = '''from django import forms
from .models import VisitBooking

class VisitBookingForm(forms.ModelForm):
    class Meta:
        model = VisitBooking
        fields = ['exhibition', 'visit_date', 'tickets_count']
        widgets = {
            'exhibition': forms.Select(attrs={'class': 'form-select'}),
            'visit_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'tickets_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import Exhibition, VisitBooking
from .forms import VisitBookingForm

def exhibition_list(request):
    exhibitions = Exhibition.objects.all().order_by('start_date')
    temp_conf = request.session.get('temp_museum_booking')
    return render(request, 'q19_museum_booking/list.html', {'exhibitions': exhibitions, 'temp_conf': temp_conf})

def exhibition_detail(request, pk):
    try:
        exhibition = get_object_or_404(Exhibition, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Exhibition #{pk} was not found."}, status=404)
    return render(request, 'q19_museum_booking/detail.html', {'exhibition': exhibition})

@login_required
def book_visit(request, pk=None):
    initial = {}
    if pk:
        initial['exhibition'] = get_object_or_404(Exhibition, pk=pk)
    if request.method == 'POST':
        form = VisitBookingForm(request.POST)
        if form.is_valid():
            b = form.save(commit=False)
            b.user = request.user
            b.total_amount = b.tickets_count * b.exhibition.ticket_price
            b.save()
            # Session to store temporary booking confirmation
            request.session['temp_museum_booking'] = {
                'token': b.confirmation_token,
                'exhibition': b.exhibition.title,
                'tickets': b.tickets_count,
                'amount': float(b.total_amount),
            }
            messages.success(request, f"Museum visit booked! Token: {b.confirmation_token}")
            return redirect('q19_museum_booking:my_bookings')
    else:
        form = VisitBookingForm(initial=initial)
    return render(request, 'q19_museum_booking/form.html', {'form': form, 'title': 'Book Museum Visit'})

@login_required
def my_bookings(request):
    bookings = VisitBooking.objects.filter(user=request.user).select_related('exhibition').order_by('-booked_at')
    temp_conf = request.session.get('temp_museum_booking')
    return render(request, 'q19_museum_booking/history.html', {'bookings': bookings, 'temp_conf': temp_conf})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q19_museum_booking'

urlpatterns = [
    path('', views.exhibition_list, name='list'),
    path('exhibition/<int:pk>/', views.exhibition_detail, name='detail'),
    path('book/', views.book_visit, name='book'),
    path('book/<int:pk>/', views.book_visit, name='book_exhibition'),
    path('my/', views.my_bookings, name='my_bookings'),
]
'''
    a = '''from django.contrib import admin
from .models import Exhibition, VisitBooking

@admin.register(Exhibition)
class ExhibitionAdmin(admin.ModelAdmin):
    list_display = ('title', 'curator', 'start_date', 'end_date', 'ticket_price')

@admin.register(VisitBooking)
class VisitBookingAdmin(admin.ModelAdmin):
    list_display = ('confirmation_token', 'user', 'exhibition', 'visit_date', 'tickets_count', 'total_amount')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q19 - Museum Exhibitions{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q19</span>
            <h3 class="fw-bold mb-0">Museum Exhibitions & Visit Booking</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q19_museum_booking:my_bookings' %}" class="btn btn-outline-secondary btn-sm">My Tickets</a>
            <a href="{% url 'q19_museum_booking:book' %}" class="btn btn-primary btn-sm">Book Tickets</a>
        </div>
    </div>
    {% if temp_conf %}
        <div class="alert alert-success py-2 small mb-4">
            <i class="bi bi-ticket-perforated"></i> <strong>Recent Session Booking:</strong> {{ temp_conf.tickets }} ticket(s) for {{ temp_conf.exhibition }} (Code: <code>{{ temp_conf.token }}</code>).
        </div>
    {% endif %}
    <div class="row g-4">
        {% for e in exhibitions %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">Until {{ e.end_date }}</span>
                    <span class="badge bg-success">Rs. {{ e.ticket_price }}/person</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ e.title }}</h5>
                    <p class="small text-muted mb-2">Curator: {{ e.curator }}</p>
                    <p class="small text-secondary">{{ e.description|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q19_museum_booking:detail' pk=e.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q19_museum_booking:book_exhibition' pk=e.pk %}" class="btn btn-primary btn-sm">Book Slot</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No exhibitions currently hosted.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q19 - {{ exhibition.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ exhibition.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ exhibition.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Curator:</strong> <span>{{ exhibition.curator }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Dates:</strong> <span>{{ exhibition.start_date }} to {{ exhibition.end_date }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Ticket Price:</strong> <span class="fw-bold text-success">Rs. {{ exhibition.ticket_price }}</span></li>
                    </ul>
                    <a href="{% url 'q19_museum_booking:book_exhibition' pk=exhibition.pk %}" class="btn btn-primary w-100">Book Visit Slot</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q19 - Book Visit{% endblock %}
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
                            <a href="{% url 'q19_museum_booking:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Confirm Booking</button>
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
{% block title %}Q19 - My Museum Bookings{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Museum Visit Tickets</h3>
        <a href="{% url 'q19_museum_booking:list' %}" class="btn btn-primary btn-sm">Explore Exhibitions</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Token</th><th>Exhibition</th><th>Visit Date</th><th>Tickets</th><th>Total Paid</th></tr>
                </thead>
                <tbody>
                    {% for b in bookings %}
                    <tr>
                        <td class="font-monospace fw-bold text-primary">{{ b.confirmation_token }}</td>
                        <td class="fw-bold">{{ b.exhibition.title }}</td>
                        <td>{{ b.visit_date }}</td>
                        <td>{{ b.tickets_count }}</td>
                        <td class="text-success fw-bold">Rs. {{ b.total_amount }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No museum bookings found.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q19_museum_booking', 'Q19: Museum Visit Booking', m, f, v, u, a, tmpl)

def build_q20():
    m = '''from django.db import models
from django.contrib.auth.models import User

class ResearcherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='researcher_profile')
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, default='Assistant Professor')
    research_interests = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.user.username} ({self.department})"

class Paper(models.Model):
    researcher = models.ForeignKey(ResearcherProfile, on_delete=models.CASCADE, related_name='papers')
    title = models.CharField(max_length=200)
    journal_name = models.CharField(max_length=150)
    publication_year = models.IntegerField(default=2024)
    doi_or_url = models.CharField(max_length=200, blank=True)
    abstract = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.publication_year})"
'''
    f = '''from django import forms
from .models import Paper

class PaperForm(forms.ModelForm):
    class Meta:
        model = Paper
        fields = ['title', 'journal_name', 'publication_year', 'doi_or_url', 'abstract']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'journal_name': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'doi_or_url': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'https://doi.org/...'}),
            'abstract': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import ResearcherProfile, Paper
from .forms import PaperForm

def paper_list(request):
    papers = Paper.objects.all().select_related('researcher__user').order_by('-publication_year')
    return render(request, 'q20_research_paper/list.html', {'papers': papers})

def paper_detail(request, pk):
    try:
        paper = get_object_or_404(Paper, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Paper #{pk} was not found."}, status=404)
    return render(request, 'q20_research_paper/detail.html', {'paper': paper})

@login_required
def submit_paper(request):
    # Researcher permission check
    profile, _ = ResearcherProfile.objects.get_or_create(user=request.user, defaults={'department': 'Computer Science'})
    if request.method == 'POST':
        form = PaperForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.researcher = profile
            p.save()
            messages.success(request, f"Paper reference '{p.title}' added to repository!")
            return redirect('q20_research_paper:detail', pk=p.pk)
    else:
        form = PaperForm()
    return render(request, 'q20_research_paper/form.html', {'form': form, 'title': 'Submit Research Paper Reference'})

@login_required
def my_papers(request):
    profile = ResearcherProfile.objects.filter(user=request.user).first()
    papers = Paper.objects.filter(researcher=profile) if profile else []
    return render(request, 'q20_research_paper/history.html', {'papers': papers})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q20_research_paper'

urlpatterns = [
    path('', views.paper_list, name='list'),
    path('paper/<int:pk>/', views.paper_detail, name='detail'),
    path('submit/', views.submit_paper, name='submit'),
    path('my/', views.my_papers, name='my_papers'),
]
'''
    a = '''from django.contrib import admin
from .models import ResearcherProfile, Paper

@admin.register(ResearcherProfile)
class ResearcherProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'designation')

@admin.register(Paper)
class PaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'researcher', 'journal_name', 'publication_year')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q20 - Research Papers{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q20</span>
            <h3 class="fw-bold mb-0">Research Paper Repository</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q20_research_paper:my_papers' %}" class="btn btn-outline-secondary btn-sm">My Papers</a>
            <a href="{% url 'q20_research_paper:submit' %}" class="btn btn-primary btn-sm">Submit Paper</a>
        </div>
    </div>
    <div class="row g-4">
        {% for p in papers %}
        <div class="col-md-6">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-dark">{{ p.publication_year }}</span>
                    <span class="badge bg-light text-muted border">{{ p.researcher.department }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ p.title }}</h5>
                    <p class="small text-muted mb-2">Author: {{ p.researcher.user.username }} &bull; {{ p.journal_name }}</p>
                    <p class="small text-secondary">{{ p.abstract|truncatewords:25 }}</p>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q20_research_paper:detail' pk=p.pk %}" class="btn btn-outline-primary btn-sm">Full Reference</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No papers submitted.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q20 - {{ paper.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ paper.title }}</h5></div>
                <div class="card-body p-4">
                    <h6 class="text-muted fw-bold small">ABSTRACT</h6>
                    <p>{{ paper.abstract }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Lead Researcher:</strong> <span>{{ paper.researcher.user.username }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Journal / Conference:</strong> <span>{{ paper.journal_name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Year:</strong> <span>{{ paper.publication_year }}</span></li>
                        {% if paper.doi_or_url %}
                            <li class="list-group-item d-flex justify-content-between"><strong>DOI / URL:</strong> <span><a href="{{ paper.doi_or_url }}" target="_blank">{{ paper.doi_or_url }}</a></span></li>
                        {% endif %}
                    </ul>
                    <a href="{% url 'q20_research_paper:list' %}" class="btn btn-outline-secondary">Back to Repository</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q20 - Submit Paper{% endblock %}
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
                            <a href="{% url 'q20_research_paper:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Reference</button>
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
{% block title %}Q20 - My Research Papers{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Submitted Papers</h3>
        <a href="{% url 'q20_research_paper:submit' %}" class="btn btn-primary btn-sm">Add New Paper</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Title</th><th>Journal</th><th>Year</th></tr>
                </thead>
                <tbody>
                    {% for p in papers %}
                    <tr>
                        <td class="fw-bold">{{ p.title }}</td>
                        <td>{{ p.journal_name }}</td>
                        <td>{{ p.publication_year }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="3" class="text-center py-4 text-muted">No papers logged yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q20_research_paper', 'Q20: Research Paper Repository', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q17()
    build_q18()
    build_q19()
    build_q20()
    print("Q17 - Q20 built.")
