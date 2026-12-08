from generate_q03_to_q31 import build_app

def build_q11():
    m = '''from django.db import models

class SportsEquipment(models.Model):
    name = models.CharField(max_length=100)
    sport = models.CharField(max_length=50)
    quantity_total = models.IntegerField(default=10)
    quantity_available = models.IntegerField(default=10)
    condition = models.CharField(max_length=50, default='Good')

    def __str__(self):
        return f"{self.name} ({self.sport})"

class MaintenanceCheck(models.Model):
    equipment = models.ForeignKey(SportsEquipment, on_delete=models.CASCADE, related_name='maintenance_checks')
    check_date = models.DateField()
    performed_by = models.CharField(max_length=100)
    notes = models.TextField()
    status = models.CharField(max_length=50, default='Operational')
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Check on {self.equipment.name} ({self.check_date})"
'''
    f = '''from django import forms
from .models import MaintenanceCheck

class MaintenanceCheckForm(forms.ModelForm):
    class Meta:
        model = MaintenanceCheck
        fields = ['equipment', 'check_date', 'performed_by', 'status', 'notes']
        widgets = {
            'equipment': forms.Select(attrs={'class': 'form-select'}),
            'check_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'performed_by': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(choices=[('Operational', 'Operational'), ('Repairs Needed', 'Repairs Needed'), ('Condemned', 'Condemned')], attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import SportsEquipment, MaintenanceCheck
from .forms import MaintenanceCheckForm

def equipment_list(request):
    items = SportsEquipment.objects.all().order_by('sport')
    return render(request, 'q11_sports_inventory/list.html', {'items': items})

def equipment_detail(request, pk):
    try:
        item = get_object_or_404(SportsEquipment, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Sports equipment #{pk} not found."}, status=404)
    checks = item.maintenance_checks.all().order_by('-check_date')
    return render(request, 'q11_sports_inventory/detail.html', {'item': item, 'checks': checks})

@login_required
def add_maintenance(request, pk=None):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff permission required to log maintenance.")
    initial = {}
    if pk:
        initial['equipment'] = get_object_or_404(SportsEquipment, pk=pk)
    if request.method == 'POST':
        form = MaintenanceCheckForm(request.POST)
        if form.is_valid():
            chk = form.save()
            messages.success(request, f"Maintenance check logged for {chk.equipment.name}!")
            return redirect('q11_sports_inventory:detail', pk=chk.equipment.pk)
    else:
        form = MaintenanceCheckForm(initial=initial)
    return render(request, 'q11_sports_inventory/form.html', {'form': form, 'title': 'Record Equipment Maintenance'})

@login_required
def maintenance_log(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    checks = MaintenanceCheck.objects.all().select_related('equipment').order_by('-check_date')
    return render(request, 'q11_sports_inventory/history.html', {'checks': checks})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q11_sports_inventory'

urlpatterns = [
    path('', views.equipment_list, name='list'),
    path('item/<int:pk>/', views.equipment_detail, name='detail'),
    path('maintenance/new/', views.add_maintenance, name='maintenance_new'),
    path('maintenance/new/<int:pk>/', views.add_maintenance, name='maintenance_item'),
    path('maintenance/logs/', views.maintenance_log, name='maintenance_logs'),
]
'''
    a = '''from django.contrib import admin
from .models import SportsEquipment, MaintenanceCheck

@admin.register(SportsEquipment)
class SportsEquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'sport', 'quantity_total', 'quantity_available', 'condition')
    list_filter = ('sport', 'condition')

@admin.register(MaintenanceCheck)
class MaintenanceCheckAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'check_date', 'performed_by', 'status')
    list_filter = ('status', 'check_date')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q11 - Sports Inventory{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q11</span>
            <h3 class="fw-bold mb-0">Sports Equipment Inventory</h3>
            <p class="text-muted small mb-0">Sports items, gear stocks, and routine maintenance logs.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q11_sports_inventory:maintenance_logs' %}" class="btn btn-warning btn-sm"><i class="bi bi-tools"></i> Maintenance Logs (Staff)</a>
            <a href="{% url 'q11_sports_inventory:maintenance_new' %}" class="btn btn-primary btn-sm">Log Check</a>
        </div>
    </div>
    <div class="row g-4">
        {% for e in items %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-dark">{{ e.sport }}</span>
                    <span class="badge bg-success">{{ e.quantity_available }} Available</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ e.name }}</h5>
                    <p class="small text-muted mb-1">Total Stock: {{ e.quantity_total }} | Condition: {{ e.condition }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q11_sports_inventory:detail' pk=e.pk %}" class="btn btn-outline-primary btn-sm">Details & Checks</a>
                    <a href="{% url 'q11_sports_inventory:maintenance_item' pk=e.pk %}" class="btn btn-outline-warning btn-sm">Log Check</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No sports equipment found.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q11 - {{ item.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row">
        <div class="col-md-5 mb-4">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ item.name }}</h5></div>
                <div class="card-body">
                    <ul class="list-group list-group-flush mb-3">
                        <li class="list-group-item d-flex justify-content-between"><strong>Sport:</strong> <span>{{ item.sport }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Stock Available:</strong> <span>{{ item.quantity_available }} / {{ item.quantity_total }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Overall Condition:</strong> <span>{{ item.condition }}</span></li>
                    </ul>
                    <a href="{% url 'q11_sports_inventory:maintenance_item' pk=item.pk %}" class="btn btn-warning w-100">Log Maintenance Check</a>
                </div>
            </div>
        </div>
        <div class="col-md-7">
            <h4 class="fw-bold mb-3">Maintenance History</h4>
            {% for c in checks %}
            <div class="card mb-2 border-0 shadow-sm">
                <div class="card-body py-2">
                    <div class="d-flex justify-content-between">
                        <strong>{{ c.check_date }}</strong>
                        <span class="badge bg-secondary">{{ c.status }}</span>
                    </div>
                    <p class="small text-muted mb-0">Inspector: {{ c.performed_by }} | {{ c.notes }}</p>
                </div>
            </div>
            {% empty %}
            <div class="alert alert-light border">No maintenance records logged yet.</div>
            {% endfor %}
            <a href="{% url 'q11_sports_inventory:list' %}" class="btn btn-outline-secondary btn-sm mt-3">Back to Inventory</a>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q11 - Record Maintenance{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-warning text-dark py-3"><h5 class="mb-0">{{ title }}</h5></div>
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
                            <a href="{% url 'q11_sports_inventory:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-warning">Save Check</button>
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
{% block title %}Q11 - Maintenance Log{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">Staff Maintenance Logs</h3>
        <a href="{% url 'q11_sports_inventory:list' %}" class="btn btn-primary btn-sm">Equipment Inventory</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Equipment</th><th>Date</th><th>Inspector</th><th>Status</th><th>Notes</th></tr>
                </thead>
                <tbody>
                    {% for c in checks %}
                    <tr>
                        <td class="fw-bold">{{ c.equipment.name }}</td>
                        <td>{{ c.check_date }}</td>
                        <td>{{ c.performed_by }}</td>
                        <td><span class="badge bg-secondary">{{ c.status }}</span></td>
                        <td>{{ c.notes }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No maintenance checks recorded yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q11_sports_inventory', 'Q11: Sports Equipment Inventory', m, f, v, u, a, tmpl)

def build_q12():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Campaign(models.Model):
    title = models.CharField(max_length=150)
    goal_amount = models.DecimalField(max_digits=10, decimal_places=2)
    raised_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    description = models.TextField()
    end_date = models.DateField()
    coordinator = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.title} (Goal: Rs. {self.goal_amount})"

    @property
    def progress_percent(self):
        if self.goal_amount > 0:
            return min(100, int((self.raised_amount / self.goal_amount) * 100))
        return 0

class Pledge(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pledges')
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='pledges')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True)
    pledge_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} pledged Rs. {self.amount} to {self.campaign.title}"
'''
    f = '''from django import forms
from .models import Pledge

class PledgeForm(forms.ModelForm):
    class Meta:
        model = Pledge
        fields = ['campaign', 'amount', 'message']
        widgets = {
            'campaign': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Amount in INR'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Encouraging message...'}),
        }

    def clean_amount(self):
        amt = self.cleaned_data.get('amount')
        if amt and amt <= 0:
            raise forms.ValidationError("Pledge amount must be greater than zero.")
        return amt
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Campaign, Pledge
from .forms import PledgeForm

def campaign_list(request):
    campaigns = Campaign.objects.all().order_by('end_date')
    return render(request, 'q12_charity_tracker/list.html', {'campaigns': campaigns})

def campaign_detail(request, pk):
    try:
        campaign = get_object_or_404(Campaign, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Campaign #{pk} not found."}, status=404)
    pledges = campaign.pledges.select_related('user').order_by('-pledge_date')
    return render(request, 'q12_charity_tracker/detail.html', {'campaign': campaign, 'pledges': pledges})

@login_required
def make_pledge(request, pk=None):
    initial = {}
    if pk:
        initial['campaign'] = get_object_or_404(Campaign, pk=pk)
    if request.method == 'POST':
        form = PledgeForm(request.POST)
        if form.is_valid():
            pledge = form.save(commit=False)
            pledge.user = request.user
            pledge.save()
            # Update raised amount
            c = pledge.campaign
            c.raised_amount += pledge.amount
            c.save()
            messages.success(request, f"Thank you! Your pledge of Rs. {pledge.amount} to '{c.title}' was recorded.")
            return redirect('q12_charity_tracker:my_pledges')
    else:
        form = PledgeForm(initial=initial)
    return render(request, 'q12_charity_tracker/form.html', {'form': form, 'title': 'Record Donation Pledge'})

@login_required
def my_pledges(request):
    pledges = Pledge.objects.filter(user=request.user).select_related('campaign').order_by('-pledge_date')
    return render(request, 'q12_charity_tracker/history.html', {'pledges': pledges})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q12_charity_tracker'

urlpatterns = [
    path('', views.campaign_list, name='list'),
    path('campaign/<int:pk>/', views.campaign_detail, name='detail'),
    path('pledge/', views.make_pledge, name='pledge'),
    path('pledge/<int:pk>/', views.make_pledge, name='pledge_campaign'),
    path('my/', views.my_pledges, name='my_pledges'),
]
'''
    a = '''from django.contrib import admin
from .models import Campaign, Pledge

@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'goal_amount', 'raised_amount', 'end_date', 'coordinator')

@admin.register(Pledge)
class PledgeAdmin(admin.ModelAdmin):
    list_display = ('user', 'campaign', 'amount', 'pledge_date')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q12 - Charity Donation Tracker{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-success">Q12</span>
            <h3 class="fw-bold mb-0">Charity Campaigns & Pledges</h3>
            <p class="text-muted small mb-0">Browse humanitarian campaigns and make donation pledges.</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q12_charity_tracker:my_pledges' %}" class="btn btn-outline-secondary btn-sm">My Pledges</a>
            <a href="{% url 'q12_charity_tracker:pledge' %}" class="btn btn-success btn-sm">Pledge Support</a>
        </div>
    </div>
    <div class="row g-4">
        {% for c in campaigns %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-success">Ends {{ c.end_date }}</span>
                    <span class="badge bg-light text-muted border">{{ c.progress_percent }}% Funded</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ c.title }}</h5>
                    <p class="small text-secondary">{{ c.description|truncatewords:20 }}</p>
                    <div class="progress mb-2" style="height: 10px;">
                        <div class="progress-bar bg-success" style="width: {{ c.progress_percent }}%;"></div>
                    </div>
                    <div class="d-flex justify-content-between small text-muted">
                        <span>Raised: <strong>Rs. {{ c.raised_amount }}</strong></span>
                        <span>Goal: Rs. {{ c.goal_amount }}</span>
                    </div>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q12_charity_tracker:detail' pk=c.pk %}" class="btn btn-outline-success btn-sm">View Campaign</a>
                    <a href="{% url 'q12_charity_tracker:pledge_campaign' pk=c.pk %}" class="btn btn-success btn-sm">Pledge</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No campaigns active.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q12 - {{ campaign.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row">
        <div class="col-md-6 mb-4">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white py-3"><h5 class="mb-0">{{ campaign.title }}</h5></div>
                <div class="card-body">
                    <p>{{ campaign.description }}</p>
                    <ul class="list-group list-group-flush mb-3">
                        <li class="list-group-item d-flex justify-content-between"><strong>Fundraising Target:</strong> <span>Rs. {{ campaign.goal_amount }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Total Raised:</strong> <span class="fw-bold text-success">Rs. {{ campaign.raised_amount }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Campaign Deadline:</strong> <span>{{ campaign.end_date }}</span></li>
                    </ul>
                    <a href="{% url 'q12_charity_tracker:pledge_campaign' pk=campaign.pk %}" class="btn btn-success w-100">Make a Donation Pledge</a>
                </div>
            </div>
        </div>
        <div class="col-md-6">
            <h4 class="fw-bold mb-3">Recent Pledges</h4>
            {% for p in pledges %}
            <div class="card mb-2 border-0 shadow-sm">
                <div class="card-body py-2">
                    <div class="d-flex justify-content-between">
                        <strong>{{ p.user.username }}</strong>
                        <span class="badge bg-success">Rs. {{ p.amount }}</span>
                    </div>
                    {% if p.message %}<p class="small text-muted mb-0">"{{ p.message }}"</p>{% endif %}
                </div>
            </div>
            {% empty %}
            <div class="alert alert-light border">No pledges yet for this campaign.</div>
            {% endfor %}
            <a href="{% url 'q12_charity_tracker:list' %}" class="btn btn-outline-secondary btn-sm mt-3">Back to Campaigns</a>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q12 - Make a Pledge{% endblock %}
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
                            <a href="{% url 'q12_charity_tracker:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-success">Confirm Pledge</button>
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
{% block title %}Q12 - My Pledges{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Charitable Pledges</h3>
        <a href="{% url 'q12_charity_tracker:list' %}" class="btn btn-success btn-sm">Explore Campaigns</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Campaign</th><th>Amount Pledged</th><th>Pledge Date</th><th>Note</th></tr>
                </thead>
                <tbody>
                    {% for p in pledges %}
                    <tr>
                        <td class="fw-bold">{{ p.campaign.title }}</td>
                        <td class="text-success fw-bold">Rs. {{ p.amount }}</td>
                        <td>{{ p.pledge_date|date:"M d, Y" }}</td>
                        <td>{{ p.message|default:"-" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">You have not recorded any pledges yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q12_charity_tracker', 'Q12: Charity Donation Tracker', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q11()
    build_q12()
    print("Q11 and Q12 built.")
