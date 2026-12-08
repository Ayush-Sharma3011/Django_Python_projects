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

# Q1: Campus Lost-and-Found Portal
def build_q1():
    app_dir = make_app_dirs('q01_lost_found')
    with open(app_dir / 'apps.py', 'w') as f:
        f.write('''from django.apps import AppConfig

class Q01LostFoundConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.q01_lost_found'
    verbose_name = 'Q1: Campus Lost and Found'
''')

    with open(app_dir / 'models.py', 'w') as f:
        f.write('''from django.db import models
from django.contrib.auth.models import User

class FoundItem(models.Model):
    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Books/Notes', 'Books & Study Material'),
        ('Cards/ID', 'IDs & Cards'),
        ('Accessories', 'Accessories & Clothing'),
        ('Other', 'Other Items'),
    ]
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    location_found = models.CharField(max_length=100)
    date_found = models.DateField()
    is_claimed = models.BooleanField(default=False)
    contact_email = models.EmailField(default='lostfound@college.edu')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.location_found})"

class LostReport(models.Model):
    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('Matched', 'Matched with Found Item'),
        ('Resolved', 'Resolved/Closed'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lost_reports')
    item_name = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=FoundItem.CATEGORY_CHOICES)
    description = models.TextField()
    last_seen_location = models.CharField(max_length=100)
    date_lost = models.DateField()
    contact_phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    matched_item = models.ForeignKey(FoundItem, on_delete=models.SET_NULL, null=True, blank=True, related_name='matching_reports')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lost: {self.item_name} by {self.user.username}"
''')

    with open(app_dir / 'forms.py', 'w') as f:
        f.write('''from django import forms
from .models import LostReport

class LostReportForm(forms.ModelForm):
    class Meta:
        model = LostReport
        fields = ['item_name', 'category', 'description', 'last_seen_location', 'date_lost', 'contact_phone']
        widgets = {
            'item_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Blue Dell Laptop Bag'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Key identifiers, colors, brand...'}),
            'last_seen_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Central Library 2nd Floor'}),
            'date_lost': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact phone number'}),
        }

    def clean_item_name(self):
        name = self.cleaned_data.get('item_name', '').strip()
        if len(name) < 3:
            raise forms.ValidationError("Item name must be at least 3 characters.")
        return name
''')

    with open(app_dir / 'views.py', 'w') as f:
        f.write('''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponse
from .models import FoundItem, LostReport
from .forms import LostReportForm

def item_list(request):
    # Session or cookie preference
    cat_pref = request.session.get('q1_category', request.COOKIES.get('q1_cat_cookie', ''))
    selected_cat = request.GET.get('category', cat_pref)

    items = FoundItem.objects.all().order_by('-date_found')
    if selected_cat and selected_cat != 'All':
        items = items.filter(category=selected_cat)
        request.session['q1_category'] = selected_cat

    categories = [c[0] for c in FoundItem.CATEGORY_CHOICES]
    response = render(request, 'q01_lost_found/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': selected_cat,
    })
    if selected_cat:
        response.set_cookie('q1_cat_cookie', selected_cat, max_age=3600*24)
    return response

def item_detail(request, pk):
    try:
        item = get_object_or_404(FoundItem, pk=pk)
    except Http404:
        return render(request, '404.html', {
            'error_message': f"Found Item with ID #{pk} does not exist in our lost-and-found records."
        }, status=404)
    return render(request, 'q01_lost_found/detail.html', {'item': item})

@login_required
def report_lost(request):
    if request.method == 'POST':
        form = LostReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()
            messages.success(request, f"Lost report for '{report.item_name}' registered successfully!")
            # POST-Redirect-GET pattern
            return redirect('q01_lost_found:my_reports')
        else:
            messages.error(request, "Please correct the form errors.")
    else:
        form = LostReportForm()
    return render(request, 'q01_lost_found/form.html', {'form': form, 'title': 'Report a Lost Item'})

@login_required
def my_reports(request):
    reports = LostReport.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'q01_lost_found/history.html', {'reports': reports})

def set_preference(request):
    cat = request.GET.get('cat', 'All')
    request.session['q1_category'] = cat
    messages.info(request, f"Preference saved: Default category set to '{cat}'.")
    response = redirect('q01_lost_found:list')
    response.set_cookie('q1_cat_cookie', cat, max_age=86400)
    return response
''')

    with open(app_dir / 'urls.py', 'w') as f:
        f.write('''from django.urls import path
from . import views

app_name = 'q01_lost_found'

urlpatterns = [
    path('', views.item_list, name='list'),
    path('item/<int:pk>/', views.item_detail, name='detail'),
    path('new/', views.report_lost, name='report_lost'),
    path('my/', views.my_reports, name='my_reports'),
    path('set-preference/', views.set_preference, name='set_preference'),
]
''')

    with open(app_dir / 'admin.py', 'w') as f:
        f.write('''from django.contrib import admin
from .models import FoundItem, LostReport

@admin.register(FoundItem)
class FoundItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location_found', 'date_found', 'is_claimed')
    list_filter = ('category', 'is_claimed', 'date_found')
    search_fields = ('title', 'location_found', 'description')

@admin.register(LostReport)
class LostReportAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'user', 'category', 'date_lost', 'status')
    list_filter = ('category', 'status', 'date_lost')
    search_fields = ('item_name', 'user__username', 'description')
''')

    tmpl = app_dir / 'templates' / 'q01_lost_found'
    with open(tmpl / 'list.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q1: Campus Lost and Found Portal{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q1</span>
            <h3 class="fw-bold mb-0">Campus Lost-and-Found Portal</h3>
            <p class="text-muted small mb-0">Browse found items or submit a report for an item you have lost.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q01_lost_found:my_reports' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-clock-history"></i> My Reports</a>
            <a href="{% url 'q01_lost_found:report_lost' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus-circle"></i> Report Lost Item</a>
        </div>
    </div>

    <!-- Category Filter with Session/Cookie Memory -->
    <div class="card p-3 border-0 shadow-sm mb-4">
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-2">
            <div class="d-flex flex-wrap align-items-center gap-2">
                <span class="small fw-semibold text-muted"><i class="bi bi-filter"></i> Category Filter:</span>
                <a href="{% url 'q01_lost_found:set_preference' %}?cat=All" class="btn btn-sm {% if not selected_cat or selected_cat == 'All' %}btn-primary{% else %}btn-outline-secondary{% endif %}">All</a>
                {% for c in categories %}
                    <a href="{% url 'q01_lost_found:set_preference' %}?cat={{ c }}" class="btn btn-sm {% if selected_cat == c %}btn-primary{% else %}btn-outline-secondary{% endif %}">{{ c }}</a>
                {% endfor %}
            </div>
            <span class="small text-muted font-monospace"><i class="bi bi-cookie"></i> Preference stored in Session & Cookie</span>
        </div>
    </div>

    <div class="row g-4">
        {% for item in items %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between align-items-center">
                    <span class="badge bg-secondary-subtle text-secondary border">{{ item.category }}</span>
                    {% if item.is_claimed %}
                        <span class="badge bg-success">Claimed</span>
                    {% else %}
                        <span class="badge bg-warning text-dark">Unclaimed</span>
                    {% endif %}
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ item.title }}</h5>
                    <p class="card-text text-muted small">{{ item.description|truncatewords:20 }}</p>
                    <ul class="list-unstyled small text-muted mb-0">
                        <li><i class="bi bi-geo-alt text-danger"></i> <strong>Found at:</strong> {{ item.location_found }}</li>
                        <li><i class="bi bi-calendar3 text-primary"></i> <strong>Date:</strong> {{ item.date_found }}</li>
                    </ul>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between align-items-center">
                    <a href="{% url 'q01_lost_found:detail' pk=item.pk %}" class="btn btn-outline-primary btn-sm"><i class="bi bi-eye"></i> View Details</a>
                    <a href="{% url 'q01_lost_found:detail' pk=99999 %}" class="btn btn-link btn-sm text-danger text-decoration-none" title="Test 404 handler">Test 404</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center py-5 text-muted">
            <i class="bi bi-inbox display-4 d-block mb-2"></i>
            No found items currently listed in this category.
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'detail.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q1 - {{ item.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3 d-flex justify-content-between align-items-center">
                    <h5 class="mb-0">{{ item.title }}</h5>
                    <span class="badge bg-light text-primary">{{ item.category }}</span>
                </div>
                <div class="card-body p-4">
                    <div class="mb-3">
                        <h6 class="text-muted small fw-bold">ITEM DESCRIPTION</h6>
                        <p>{{ item.description }}</p>
                    </div>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Found Location:</strong> <span>{{ item.location_found }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Date Found:</strong> <span>{{ item.date_found }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Current Status:</strong> 
                            {% if item.is_claimed %}<span class="badge bg-success">Claimed</span>{% else %}<span class="badge bg-warning text-dark">Awaiting Claim</span>{% endif %}
                        </li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Enquiry Contact:</strong> <span>{{ item.contact_email }}</span></li>
                    </ul>
                    <div class="d-flex justify-content-between">
                        <a href="{% url 'q01_lost_found:list' %}" class="btn btn-outline-secondary"><i class="bi bi-arrow-left"></i> Back to Found Items</a>
                        <a href="{% url 'q01_lost_found:report_lost' %}" class="btn btn-primary"><i class="bi bi-flag"></i> This matches my lost item</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'form.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q1 - {{ title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-megaphone-fill me-2"></i>{{ title }}</h5>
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
                            <a href="{% url 'q01_lost_found:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary"><i class="bi bi-send-check"></i> Submit Lost Report (POST)</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'history.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q1 - My Lost Reports{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <h3 class="fw-bold mb-0"><i class="bi bi-journal-text text-primary me-2"></i>My Reported Lost Items</h3>
            <p class="text-muted small mb-0">Protected view displaying submissions tied to your student account.</p>
        </div>
        <a href="{% url 'q01_lost_found:report_lost' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus-circle"></i> File New Report</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Item Name</th>
                        <th>Category</th>
                        <th>Last Seen</th>
                        <th>Date Lost</th>
                        <th>Status</th>
                        <th>Matched Found Item</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in reports %}
                    <tr>
                        <td class="fw-bold">{{ r.item_name }}</td>
                        <td><span class="badge bg-secondary-subtle text-secondary">{{ r.category }}</span></td>
                        <td>{{ r.last_seen_location }}</td>
                        <td>{{ r.date_lost }}</td>
                        <td>
                            {% if r.status == 'Open' %}<span class="badge bg-warning text-dark">Open</span>
                            {% elif r.status == 'Matched' %}<span class="badge bg-info text-dark">Matched</span>
                            {% else %}<span class="badge bg-success">Resolved</span>{% endif %}
                        </td>
                        <td>
                            {% if r.matched_item %}
                                <a href="{% url 'q01_lost_found:detail' pk=r.matched_item.pk %}" class="btn btn-sm btn-outline-success">View #{{ r.matched_item.id }}</a>
                            {% else %}
                                <span class="text-muted small">None yet</span>
                            {% endif %}
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">You have not reported any lost items yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''')
    print("Q1 built.")

def build_q2():
    app_dir = make_app_dirs('q02_cafeteria')
    with open(app_dir / 'apps.py', 'w') as f:
        f.write('''from django.apps import AppConfig

class Q02CafeteriaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.q02_cafeteria'
    verbose_name = 'Q2: Cafeteria Menu and Feedback'
''')

    with open(app_dir / 'models.py', 'w') as f:
        f.write('''from django.db import models
from django.contrib.auth.models import User

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Breakfast', 'Breakfast Specials'),
        ('Lunch', 'Lunch Meals'),
        ('Snacks', 'Beverages & Snacks'),
        ('Dinner', 'Dinner Combos'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    is_available = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} (Rs. {self.price})"

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cafeteria_feedbacks')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='feedbacks')
    rating = models.IntegerField(choices=[(i, f"{i} Stars") for i in range(1, 6)])
    comments = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rating}* by {self.user.username} on {self.menu_item.name}"
''')

    with open(app_dir / 'forms.py', 'w') as f:
        f.write('''from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['menu_item', 'rating', 'comments']
        widgets = {
            'menu_item': forms.Select(attrs={'class': 'form-select'}),
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Share your food review...'}),
        }

    def clean_comments(self):
        c = self.cleaned_data.get('comments', '').strip()
        if len(c) < 5:
            raise forms.ValidationError("Comments must be at least 5 characters long.")
        return c
''')

    with open(app_dir / 'views.py', 'w') as f:
        f.write('''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import MenuItem, Feedback
from .forms import FeedbackForm

def menu_list(request):
    cat = request.GET.get('category')
    items = MenuItem.objects.all().order_by('category', 'name')
    if cat:
        items = items.filter(category=cat)
    categories = [c[0] for c in MenuItem.CATEGORY_CHOICES]
    return render(request, 'q02_cafeteria/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': cat,
    })

def item_detail(request, pk):
    try:
        item = get_object_or_404(MenuItem, pk=pk)
    except Http404:
        return render(request, '404.html', {
            'error_message': f"Menu Item with ID #{pk} was not found on today's cafeteria menu."
        }, status=404)
    feedbacks = item.feedbacks.select_related('user').order_by('-created_at')
    return render(request, 'q02_cafeteria/detail.html', {'item': item, 'feedbacks': feedbacks})

@login_required
def submit_feedback(request, item_pk=None):
    initial_data = {}
    if item_pk:
        item = get_object_or_404(MenuItem, pk=item_pk)
        initial_data['menu_item'] = item

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.user = request.user
            fb.save()
            messages.success(request, f"Thank you! Your feedback for '{fb.menu_item.name}' was posted.")
            return redirect('q02_cafeteria:my_feedback')
        else:
            messages.error(request, "Please correct the errors in your feedback submission.")
    else:
        form = FeedbackForm(initial=initial_data)
    return render(request, 'q02_cafeteria/form.html', {'form': form, 'title': 'Submit Cafeteria Feedback'})

@login_required
def my_feedback(request):
    feedbacks = Feedback.objects.filter(user=request.user).select_related('menu_item').order_by('-created_at')
    return render(request, 'q02_cafeteria/history.html', {'feedbacks': feedbacks})

@login_required
def delete_feedback(request, pk):
    fb = get_object_or_404(Feedback, pk=pk)
    # Ownership check
    if fb.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("You can only delete your own feedback!")
    fb.delete()
    messages.info(request, "Feedback entry deleted successfully.")
    return redirect('q02_cafeteria:my_feedback')
''')

    with open(app_dir / 'urls.py', 'w') as f:
        f.write('''from django.urls import path
from . import views

app_name = 'q02_cafeteria'

urlpatterns = [
    path('', views.menu_list, name='list'),
    path('item/<int:pk>/', views.item_detail, name='detail'),
    path('feedback/new/', views.submit_feedback, name='submit_feedback'),
    path('feedback/new/<int:item_pk>/', views.submit_feedback, name='submit_item_feedback'),
    path('my/', views.my_feedback, name='my_feedback'),
    path('feedback/<int:pk>/delete/', views.delete_feedback, name='delete_feedback'),
]
''')

    with open(app_dir / 'admin.py', 'w') as f:
        f.write('''from django.contrib import admin
from .models import MenuItem, Feedback

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('menu_item', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('menu_item__name', 'user__username', 'comments')
''')

    tmpl = app_dir / 'templates' / 'q02_cafeteria'
    with open(tmpl / 'list.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q2 - Cafeteria Menu{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q2</span>
            <h3 class="fw-bold mb-0">Campus Cafeteria Daily Menu</h3>
            <p class="text-muted small mb-0">Check out today's specials and share your dining feedback.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q02_cafeteria:my_feedback' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-chat-quote"></i> My Feedback</a>
            <a href="{% url 'q02_cafeteria:submit_feedback' %}" class="btn btn-primary btn-sm"><i class="bi bi-pencil-square"></i> Give Feedback</a>
        </div>
    </div>

    <!-- Category Tabs -->
    <div class="d-flex flex-wrap gap-2 mb-4">
        <a href="{% url 'q02_cafeteria:list' %}" class="btn btn-sm {% if not selected_cat %}btn-dark{% else %}btn-outline-secondary{% endif %}">All Items</a>
        {% for c in categories %}
            <a href="{% url 'q02_cafeteria:list' %}?category={{ c }}" class="btn btn-sm {% if selected_cat == c %}btn-dark{% else %}btn-outline-secondary{% endif %}">{{ c }}</a>
        {% endfor %}
    </div>

    <div class="row g-4">
        {% for item in items %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between align-items-center">
                    <span class="badge bg-secondary-subtle text-secondary">{{ item.category }}</span>
                    {% if item.is_available %}
                        <span class="badge bg-success">Available</span>
                    {% else %}
                        <span class="badge bg-danger">Sold Out</span>
                    {% endif %}
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ item.name }}</h5>
                    <p class="card-text text-muted small">{{ item.description }}</p>
                    <div class="fs-5 fw-bold text-success mb-2">Rs. {{ item.price }}</div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between align-items-center">
                    <a href="{% url 'q02_cafeteria:detail' pk=item.pk %}" class="btn btn-outline-primary btn-sm"><i class="bi bi-eye"></i> View Reviews</a>
                    <a href="{% url 'q02_cafeteria:submit_item_feedback' item_pk=item.pk %}" class="btn btn-sm btn-primary"><i class="bi bi-star"></i> Rate</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center py-5 text-muted">No items available in this category today.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'detail.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q2 - {{ item.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row">
        <div class="col-md-5 mb-4">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3">
                    <h5 class="mb-0">{{ item.name }}</h5>
                </div>
                <div class="card-body">
                    <p class="text-muted">{{ item.description }}</p>
                    <ul class="list-group list-group-flush mb-3">
                        <li class="list-group-item d-flex justify-content-between"><strong>Category:</strong> <span>{{ item.category }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Price:</strong> <span class="fs-5 fw-bold text-success">Rs. {{ item.price }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Status:</strong> 
                            {% if item.is_available %}<span class="badge bg-success">In Stock</span>{% else %}<span class="badge bg-danger">Unavailable</span>{% endif %}
                        </li>
                    </ul>
                    <a href="{% url 'q02_cafeteria:submit_item_feedback' item_pk=item.pk %}" class="btn btn-primary w-100"><i class="bi bi-pencil"></i> Write a Review</a>
                </div>
            </div>
        </div>
        <div class="col-md-7">
            <h4 class="fw-bold mb-3"><i class="bi bi-chat-left-dots text-primary me-2"></i>Student Reviews ({{ feedbacks.count }})</h4>
            {% for fb in feedbacks %}
                <div class="card mb-3 border-0 shadow-sm">
                    <div class="card-body">
                        <div class="d-flex justify-content-between align-items-center mb-2">
                            <span class="fw-bold">{{ fb.user.username }}</span>
                            <span class="badge bg-warning text-dark">{{ fb.rating }} / 5 Stars</span>
                        </div>
                        <p class="card-text text-muted mb-1">{{ fb.comments }}</p>
                        <small class="text-secondary">{{ fb.created_at|timesince }} ago</small>
                    </div>
                </div>
            {% empty %}
                <div class="alert alert-light border">No feedback submitted for this item yet. Be the first to review!</div>
            {% endfor %}
            <a href="{% url 'q02_cafeteria:list' %}" class="btn btn-outline-secondary btn-sm"><i class="bi bi-arrow-left"></i> Back to Menu</a>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'form.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q2 - {{ title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3">
                    <h5 class="mb-0"><i class="bi bi-star-fill me-2"></i>{{ title }}</h5>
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
                            <a href="{% url 'q02_cafeteria:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary"><i class="bi bi-check2"></i> Submit Feedback</button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''')

    with open(tmpl / 'history.html', 'w') as f:
        f.write('''{% extends 'base.html' %}
{% block title %}Q2 - My Feedback History{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <h3 class="fw-bold mb-0">My Submitted Cafeteria Feedback</h3>
            <p class="text-muted small mb-0">Demonstrating ownership checks: You can only delete/manage your own reviews.</p>
        </div>
        <a href="{% url 'q02_cafeteria:submit_feedback' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus"></i> New Feedback</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Menu Item</th>
                        <th>Rating</th>
                        <th>Comments</th>
                        <th>Submitted</th>
                        <th>Actions (Ownership)</th>
                    </tr>
                </thead>
                <tbody>
                    {% for fb in feedbacks %}
                    <tr>
                        <td class="fw-bold">{{ fb.menu_item.name }}</td>
                        <td><span class="badge bg-warning text-dark">{{ fb.rating }} Stars</span></td>
                        <td>{{ fb.comments }}</td>
                        <td class="small text-muted">{{ fb.created_at|date:"M d, Y" }}</td>
                        <td>
                            <a href="{% url 'q02_cafeteria:delete_feedback' pk=fb.pk %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('Delete this feedback?');"><i class="bi bi-trash"></i> Delete</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">You have not submitted any cafeteria reviews yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''')
    print("Q2 built.")

if __name__ == '__main__':
    build_q1()
    build_q2()
    print("Batch 1 (Q1, Q2) complete.")
