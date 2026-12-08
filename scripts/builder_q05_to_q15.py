import sys
from pathlib import Path
from generate_q03_to_q31 import build_app

def build_q5():
    m = '''from django.db import models
from django.contrib.auth.models import User

class DonationDrive(models.Model):
    title = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    drive_date = models.DateField()
    blood_group_needed = models.CharField(max_length=50, default='All Groups (A+, B+, O+, AB+)')
    contact_phone = models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.drive_date})"

class VolunteerRegistration(models.Model):
    BLOOD_GROUPS = [('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('O+', 'O+'), ('O-', 'O-'), ('AB+', 'AB+'), ('AB-', 'AB-')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blood_drives')
    drive = models.ForeignKey(DonationDrive, on_delete=models.CASCADE, related_name='volunteers')
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    phone = models.CharField(max_length=15)
    is_first_time = models.BooleanField(default=False)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.blood_group}) -> {self.drive.title}"
'''
    f = '''from django import forms
from .models import VolunteerRegistration

class VolunteerForm(forms.ModelForm):
    class Meta:
        model = VolunteerRegistration
        fields = ['drive', 'blood_group', 'phone', 'is_first_time']
        widgets = {
            'drive': forms.Select(attrs={'class': 'form-select'}),
            'blood_group': forms.Select(attrs={'class': 'form-select'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact phone'}),
            'is_first_time': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import DonationDrive, VolunteerRegistration
from .forms import VolunteerForm

def drive_list(request):
    drives = DonationDrive.objects.all().order_by('drive_date')
    return render(request, 'q05_blood_donation/list.html', {'drives': drives})

def drive_detail(request, pk):
    try:
        drive = get_object_or_404(DonationDrive, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Blood Drive #{pk} was not found."}, status=404)
    return render(request, 'q05_blood_donation/detail.html', {'drive': drive})

@login_required
def register_volunteer(request, pk=None):
    initial = {}
    if pk:
        initial['drive'] = get_object_or_404(DonationDrive, pk=pk)
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            messages.success(request, f"Volunteer registration confirmed for {reg.drive.title}!")
            return redirect('q05_blood_donation:my_history')
    else:
        form = VolunteerForm(initial=initial)
    return render(request, 'q05_blood_donation/form.html', {'form': form, 'title': 'Register as Blood Donor / Volunteer'})

@login_required
def my_history(request):
    regs = VolunteerRegistration.objects.filter(user=request.user).select_related('drive')
    return render(request, 'q05_blood_donation/history.html', {'regs': regs})

@login_required
def organiser_view(request):
    if not (request.user.groups.filter(name='Organiser').exists() or request.user.is_staff):
        return HttpResponseForbidden("Forbidden: Organiser group access required.")
    all_regs = VolunteerRegistration.objects.all().select_related('user', 'drive').order_by('-registered_at')
    return render(request, 'q05_blood_donation/organiser.html', {'regs': all_regs})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q05_blood_donation'

urlpatterns = [
    path('', views.drive_list, name='list'),
    path('drive/<int:pk>/', views.drive_detail, name='detail'),
    path('register/', views.register_volunteer, name='register'),
    path('register/<int:pk>/', views.register_volunteer, name='register_drive'),
    path('my/', views.my_history, name='my_history'),
    path('organiser/', views.organiser_view, name='organiser'),
]
'''
    a = '''from django.contrib import admin
from .models import DonationDrive, VolunteerRegistration

@admin.register(DonationDrive)
class DonationDriveAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'drive_date', 'blood_group_needed', 'contact_phone')
    search_fields = ('title', 'location')

@admin.register(VolunteerRegistration)
class VolunteerRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'drive', 'blood_group', 'phone', 'is_first_time', 'registered_at')
    list_filter = ('blood_group', 'is_first_time')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q5 - Blood Donation Drives{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-danger">Q5</span>
            <h3 class="fw-bold mb-0">Community Blood Donation Drives</h3>
            <p class="text-muted small mb-0">Upcoming community blood collection campaigns and donor registries.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q05_blood_donation:organiser' %}" class="btn btn-warning btn-sm"><i class="bi bi-shield-check"></i> Organiser View</a>
            <a href="{% url 'q05_blood_donation:my_history' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-person-check"></i> My Registrations</a>
            <a href="{% url 'q05_blood_donation:register' %}" class="btn btn-danger btn-sm"><i class="bi bi-heart-pulse"></i> Volunteer Now</a>
        </div>
    </div>
    <div class="row g-4">
        {% for d in drives %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-danger">{{ d.drive_date }}</span>
                    <span class="badge bg-light text-muted border">{{ d.volunteers.count }} Donors</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold text-danger">{{ d.title }}</h5>
                    <p class="small text-muted mb-2"><i class="bi bi-geo-alt"></i> {{ d.location }}</p>
                    <p class="small text-secondary">{{ d.description|truncatewords:20 }}</p>
                    <div class="badge bg-danger-subtle text-danger">{{ d.blood_group_needed }}</div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q05_blood_donation:detail' pk=d.pk %}" class="btn btn-outline-danger btn-sm">Details</a>
                    <a href="{% url 'q05_blood_donation:register_drive' pk=d.pk %}" class="btn btn-danger btn-sm">Sign Up</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No donation drives currently posted.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q5 - {{ drive.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-danger text-white py-3">
                    <h5 class="mb-0">{{ drive.title }}</h5>
                </div>
                <div class="card-body p-4">
                    <p>{{ drive.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Date of Drive:</strong> <span>{{ drive.drive_date }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Camp Venue:</strong> <span>{{ drive.location }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Blood Groups:</strong> <span>{{ drive.blood_group_needed }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Coordinator Contact:</strong> <span>{{ drive.contact_phone }}</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q05_blood_donation:list' %}" class="btn btn-outline-secondary">Back</a>
                        <a href="{% url 'q05_blood_donation:register_drive' pk=drive.pk %}" class="btn btn-danger">Register for this Drive</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q5 - Volunteer Registration{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-danger text-white py-3"><h5 class="mb-0">{{ title }}</h5></div>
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
                            <a href="{% url 'q05_blood_donation:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-danger">Confirm Volunteer Pledge</button>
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
{% block title %}Q5 - My Blood Donation History{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Volunteer Registrations</h3>
        <a href="{% url 'q05_blood_donation:list' %}" class="btn btn-danger btn-sm">Find Drives</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Drive</th><th>Blood Group</th><th>Date</th><th>Phone</th><th>First Time?</th></tr>
                </thead>
                <tbody>
                    {% for r in regs %}
                    <tr>
                        <td class="fw-bold">{{ r.drive.title }}</td>
                        <td><span class="badge bg-danger">{{ r.blood_group }}</span></td>
                        <td>{{ r.drive.drive_date }}</td>
                        <td>{{ r.phone }}</td>
                        <td>{% if r.is_first_time %}<span class="badge bg-success">Yes</span>{% else %}<span class="badge bg-secondary">No</span>{% endif %}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No volunteer registrations found.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'organiser.html': '''{% extends 'base.html' %}
{% block title %}Q5 - Organiser Roster{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Organiser Volunteer Roster</h3>
        <a href="{% url 'q05_blood_donation:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Volunteer</th><th>Drive Campaign</th><th>Blood Group</th><th>Contact</th><th>Registered At</th></tr>
                </thead>
                <tbody>
                    {% for r in regs %}
                    <tr>
                        <td class="fw-bold">{{ r.user.username }}</td>
                        <td>{{ r.drive.title }}</td>
                        <td><span class="badge bg-danger">{{ r.blood_group }}</span></td>
                        <td>{{ r.phone }}</td>
                        <td class="small text-muted">{{ r.registered_at }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No volunteers registered across campaigns.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q05_blood_donation', 'Q5: Blood Donation Drive', m, f, v, u, a, tmpl)

def build_q6():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return f"{self.name}, {self.country}"

class TravelPackage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='packages')
    title = models.CharField(max_length=150)
    duration_days = models.IntegerField(default=5)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    departure_date = models.DateField()
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.title} (Rs. {self.price})"
'''
    f = '''from django import forms
from .models import TravelPackage

class TravelPackageForm(forms.ModelForm):
    class Meta:
        model = TravelPackage
        fields = ['destination', 'title', 'duration_days', 'price', 'departure_date', 'description', 'is_active']
        widgets = {
            'destination': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'duration_days': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'departure_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Destination, TravelPackage
from .forms import TravelPackageForm

def package_list(request):
    dest_id = request.GET.get('dest')
    packages = TravelPackage.objects.filter(is_active=True).select_related('destination')
    if dest_id:
        packages = packages.filter(destination_id=dest_id)
    destinations = Destination.objects.all()
    return render(request, 'q06_travel_package/list.html', {'packages': packages, 'destinations': destinations})

def package_detail(request, pk):
    try:
        package = get_object_or_404(TravelPackage, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Travel package #{pk} does not exist."}, status=404)
    return render(request, 'q06_travel_package/detail.html', {'package': package})

@login_required
def create_package(request):
    # Staff permission check
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access Denied: Only staff members can publish travel packages.")
    if request.method == 'POST':
        form = TravelPackageForm(request.POST)
        if form.is_valid():
            pkg = form.save(commit=False)
            pkg.created_by = request.user
            pkg.save()
            messages.success(request, f"Travel package '{pkg.title}' published successfully!")
            return redirect('q06_travel_package:detail', pk=pkg.pk)
    else:
        form = TravelPackageForm()
    return render(request, 'q06_travel_package/form.html', {'form': form, 'title': 'Add New Travel Package'})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q06_travel_package'

urlpatterns = [
    path('', views.package_list, name='list'),
    path('package/<int:pk>/', views.package_detail, name='detail'),
    path('new/', views.create_package, name='create'),
]
'''
    a = '''from django.contrib import admin
from .models import Destination, TravelPackage

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')

@admin.register(TravelPackage)
class TravelPackageAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'price', 'duration_days', 'departure_date', 'is_active')
    list_filter = ('destination', 'is_active')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q6 - Travel Packages{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q6</span>
            <h3 class="fw-bold mb-0">Holiday Travel Package Catalogue</h3>
            <p class="text-muted small mb-0">Browse vacation packages or add new itineraries (Staff only).</p>
        </div>
        {% if user.is_staff or user.is_superuser %}
            <a href="{% url 'q06_travel_package:create' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus"></i> Add Package</a>
        {% endif %}
    </div>
    <div class="row g-4">
        {% for p in packages %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ p.destination.name }}</span>
                    <span class="badge bg-success">Rs. {{ p.price }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ p.title }}</h5>
                    <p class="small text-muted mb-2"><i class="bi bi-clock"></i> {{ p.duration_days }} Days | Dep: {{ p.departure_date }}</p>
                    <p class="small text-secondary">{{ p.description|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q06_travel_package:detail' pk=p.pk %}" class="btn btn-outline-primary btn-sm">View Package</a>
                    <a href="{% url 'q06_travel_package:detail' pk=99999 %}" class="btn btn-link btn-sm text-danger text-decoration-none">Test 404</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No packages found.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q6 - {{ package.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ package.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ package.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Destination:</strong> <span>{{ package.destination }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Duration:</strong> <span>{{ package.duration_days }} Days</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Price:</strong> <span class="fw-bold text-success">Rs. {{ package.price }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Departure Date:</strong> <span>{{ package.departure_date }}</span></li>
                    </ul>
                    <a href="{% url 'q06_travel_package:list' %}" class="btn btn-outline-secondary">Back to Catalogue</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q6 - Add Package{% endblock %}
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
                            <a href="{% url 'q06_travel_package:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Publish Package</button>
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
    build_app('q06_travel_package', 'Q6: Travel Package Catalogue', m, f, v, u, a, tmpl)

def build_q7():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Film(models.Model):
    title = models.CharField(max_length=150)
    director = models.CharField(max_length=100)
    release_year = models.IntegerField()
    genre = models.CharField(max_length=50)
    synopsis = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.release_year})"

class Review(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='film_reviews')
    rating = models.IntegerField(choices=[(i, f"{i} Stars") for i in range(1, 6)])
    review_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rating}* by {self.user.username} on {self.film.title}"
'''
    f = '''from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'review_text']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'review_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your thoughtful critique...'}),
        }

    def clean_review_text(self):
        t = self.cleaned_data.get('review_text', '').strip()
        if len(t) < 10:
            raise forms.ValidationError("Review must be at least 10 characters long.")
        return t
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Film, Review
from .forms import ReviewForm

def film_list(request):
    films = Film.objects.all().order_by('-release_year')
    return render(request, 'q07_movie_review/list.html', {'films': films})

def film_detail(request, pk):
    try:
        film = get_object_or_404(Film, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Film #{pk} not found in film society catalogue."}, status=404)
    reviews = film.reviews.select_related('user').order_by('-created_at')
    return render(request, 'q07_movie_review/detail.html', {'film': film, 'reviews': reviews})

@login_required
def add_review(request, pk):
    film = get_object_or_404(Film, pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.user = request.user
            rev.film = film
            rev.save()
            messages.success(request, f"Your review for '{film.title}' was posted successfully!")
            return redirect('q07_movie_review:detail', pk=film.pk)
    else:
        form = ReviewForm()
    return render(request, 'q07_movie_review/form.html', {'form': form, 'film': film})

@login_required
def my_reviews(request):
    reviews = Review.objects.filter(user=request.user).select_related('film').order_by('-created_at')
    return render(request, 'q07_movie_review/history.html', {'reviews': reviews})

@login_required
def delete_review(request, pk):
    rev = get_object_or_404(Review, pk=pk)
    # Ownership check
    if rev.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You can only delete your own reviews.")
    rev.delete()
    messages.info(request, "Review deleted.")
    return redirect('q07_movie_review:my_reviews')
'''
    u = '''from django.urls import path
from . import views

app_name = 'q07_movie_review'

urlpatterns = [
    path('', views.film_list, name='list'),
    path('film/<int:pk>/', views.film_detail, name='detail'),
    path('film/<int:pk>/review/', views.add_review, name='add_review'),
    path('my/', views.my_reviews, name='my_reviews'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),
]
'''
    a = '''from django.contrib import admin
from .models import Film, Review

@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'release_year', 'genre')
    search_fields = ('title', 'director')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('film', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q7 - Film Society Reviews{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q7</span>
            <h3 class="fw-bold mb-0">Movie Review Website</h3>
            <p class="text-muted small mb-0">Explore film catalogue, ratings, and critique submissions.</p>
        </div>
        <a href="{% url 'q07_movie_review:my_reviews' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-person-lines-fill"></i> My Reviews</a>
    </div>
    <div class="row g-4">
        {% for f in films %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-dark">{{ f.genre }}</span>
                    <span class="badge bg-secondary-subtle text-secondary">{{ f.release_year }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ f.title }}</h5>
                    <p class="small text-muted mb-2">Director: {{ f.director }}</p>
                    <p class="small text-secondary">{{ f.synopsis|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q07_movie_review:detail' pk=f.pk %}" class="btn btn-outline-primary btn-sm">Reviews ({{ f.reviews.count }})</a>
                    <a href="{% url 'q07_movie_review:add_review' pk=f.pk %}" class="btn btn-primary btn-sm">Rate Film</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No films listed.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q7 - {{ film.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row">
        <div class="col-md-5 mb-4">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ film.title }} ({{ film.release_year }})</h5></div>
                <div class="card-body">
                    <p class="text-muted">{{ film.synopsis }}</p>
                    <p><strong>Director:</strong> {{ film.director }}</p>
                    <p><strong>Genre:</strong> {{ film.genre }}</p>
                    <a href="{% url 'q07_movie_review:add_review' pk=film.pk %}" class="btn btn-primary w-100"><i class="bi bi-star"></i> Submit a Review</a>
                </div>
            </div>
        </div>
        <div class="col-md-7">
            <h4 class="fw-bold mb-3">Member Reviews</h4>
            {% for r in reviews %}
            <div class="card mb-3 border-0 shadow-sm">
                <div class="card-body">
                    <div class="d-flex justify-content-between mb-1">
                        <span class="fw-bold">{{ r.user.username }}</span>
                        <span class="badge bg-warning text-dark">{{ r.rating }} Stars</span>
                    </div>
                    <p class="text-secondary small mb-1">{{ r.review_text }}</p>
                    <small class="text-muted">{{ r.created_at|timesince }} ago</small>
                </div>
            </div>
            {% empty %}
            <div class="alert alert-light border">No reviews yet for this film.</div>
            {% endfor %}
            <a href="{% url 'q07_movie_review:list' %}" class="btn btn-outline-secondary btn-sm">Back to Movies</a>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q7 - Review {{ film.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">Review: {{ film.title }}</h5></div>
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
                            <a href="{% url 'q07_movie_review:detail' pk=film.pk %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Post Review</button>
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
{% block title %}Q7 - My Reviews{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Submitted Reviews</h3>
        <a href="{% url 'q07_movie_review:list' %}" class="btn btn-primary btn-sm">Browse Films</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Film</th><th>Rating</th><th>Review Snippet</th><th>Date</th><th>Action (Ownership)</th></tr>
                </thead>
                <tbody>
                    {% for r in reviews %}
                    <tr>
                        <td class="fw-bold">{{ r.film.title }}</td>
                        <td><span class="badge bg-warning text-dark">{{ r.rating }} Stars</span></td>
                        <td>{{ r.review_text|truncatewords:15 }}</td>
                        <td class="small text-muted">{{ r.created_at|date:"M d, Y" }}</td>
                        <td>
                            <a href="{% url 'q07_movie_review:delete_review' pk=r.pk %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('Delete this review?');"><i class="bi bi-trash"></i> Delete</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">You haven't written any film reviews yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q07_movie_review', 'Q7: Movie Review Website', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q5()
    build_q6()
    build_q7()
    print("Q5, Q6, Q7 built successfully.")
