from generate_q03_to_q31 import build_app

def build_q13():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Speaker(models.Model):
    name = models.CharField(max_length=100)
    organization = models.CharField(max_length=150)
    topic_expertise = models.CharField(max_length=100)
    bio = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return f"{self.name} ({self.organization})"

class SessionProposal(models.Model):
    STATUS_CHOICES = [('Submitted', 'Submitted'), ('Accepted', 'Accepted'), ('Under Review', 'Under Review'), ('Rejected', 'Rejected')]
    submitter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proposals')
    speaker = models.ForeignKey(Speaker, on_delete=models.SET_NULL, null=True, blank=True, related_name='proposals')
    title = models.CharField(max_length=200)
    topic = models.CharField(max_length=100)
    abstract = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Submitted')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.submitter.username}"
'''
    f = '''from django import forms
from .models import SessionProposal

class ProposalForm(forms.ModelForm):
    class Meta:
        model = SessionProposal
        fields = ['speaker', 'title', 'topic', 'abstract']
        widgets = {
            'speaker': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'topic': forms.TextInput(attrs={'class': 'form-control'}),
            'abstract': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Speaker, SessionProposal
from .forms import ProposalForm

def speaker_list(request):
    speakers = Speaker.objects.all().order_by('name')
    return render(request, 'q13_conference_speaker/list.html', {'speakers': speakers})

def speaker_detail(request, pk):
    try:
        speaker = get_object_or_404(Speaker, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Speaker #{pk} was not found."}, status=404)
    return render(request, 'q13_conference_speaker/detail.html', {'speaker': speaker})

@login_required
def submit_proposal(request):
    if request.method == 'POST':
        form = ProposalForm(request.POST)
        if form.is_valid():
            prop = form.save(commit=False)
            prop.submitter = request.user
            prop.save()
            messages.success(request, f"Session proposal '{prop.title}' submitted!")
            return redirect('q13_conference_speaker:my_proposals')
    else:
        form = ProposalForm()
    return render(request, 'q13_conference_speaker/form.html', {'form': form, 'title': 'Submit Conference Proposal'})

@login_required
def my_proposals(request):
    proposals = SessionProposal.objects.filter(submitter=request.user).order_by('-submitted_at')
    return render(request, 'q13_conference_speaker/history.html', {'proposals': proposals})

@login_required
def organiser_desk(request):
    if not (request.user.groups.filter(name='Organiser').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Conference Organiser group.")
    all_proposals = SessionProposal.objects.all().select_related('submitter', 'speaker').order_by('-submitted_at')
    return render(request, 'q13_conference_speaker/organiser.html', {'proposals': all_proposals})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q13_conference_speaker'

urlpatterns = [
    path('', views.speaker_list, name='list'),
    path('speaker/<int:pk>/', views.speaker_detail, name='detail'),
    path('propose/', views.submit_proposal, name='propose'),
    path('my/', views.my_proposals, name='my_proposals'),
    path('organiser/', views.organiser_desk, name='organiser'),
]
'''
    a = '''from django.contrib import admin
from .models import Speaker, SessionProposal

@admin.register(Speaker)
class SpeakerAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization', 'topic_expertise', 'email')

@admin.register(SessionProposal)
class SessionProposalAdmin(admin.ModelAdmin):
    list_display = ('title', 'submitter', 'speaker', 'status', 'submitted_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q13 - Conference Speakers{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q13</span>
            <h3 class="fw-bold mb-0">Academic Conference Speakers & Proposals</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q13_conference_speaker:organiser' %}" class="btn btn-warning btn-sm">Organiser Panel</a>
            <a href="{% url 'q13_conference_speaker:my_proposals' %}" class="btn btn-outline-secondary btn-sm">My Proposals</a>
            <a href="{% url 'q13_conference_speaker:propose' %}" class="btn btn-primary btn-sm">Submit Session Proposal</a>
        </div>
    </div>
    <div class="row g-4">
        {% for s in speakers %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white"><span class="badge bg-secondary">{{ s.topic_expertise }}</span></div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ s.name }}</h5>
                    <p class="small text-muted mb-2">{{ s.organization }}</p>
                    <p class="small text-secondary">{{ s.bio|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q13_conference_speaker:detail' pk=s.pk %}" class="btn btn-outline-primary btn-sm">Speaker Profile</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No speakers listed.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q13 - {{ speaker.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ speaker.name }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ speaker.bio }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Affiliation:</strong> <span>{{ speaker.organization }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Expertise:</strong> <span>{{ speaker.topic_expertise }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Email:</strong> <span>{{ speaker.email }}</span></li>
                    </ul>
                    <a href="{% url 'q13_conference_speaker:list' %}" class="btn btn-outline-secondary">Back to Directory</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q13 - Submit Proposal{% endblock %}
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
                            <a href="{% url 'q13_conference_speaker:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Proposal</button>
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
{% block title %}Q13 - My Proposals{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Submitted Session Proposals</h3>
        <a href="{% url 'q13_conference_speaker:propose' %}" class="btn btn-primary btn-sm">Submit Another</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Title</th><th>Topic</th><th>Nominated Speaker</th><th>Status</th><th>Submitted</th></tr>
                </thead>
                <tbody>
                    {% for p in proposals %}
                    <tr>
                        <td class="fw-bold">{{ p.title }}</td>
                        <td>{{ p.topic }}</td>
                        <td>{{ p.speaker.name|default:"Self / Open" }}</td>
                        <td><span class="badge bg-info text-dark">{{ p.status }}</span></td>
                        <td>{{ p.submitted_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No session proposals submitted.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'organiser.html': '''{% extends 'base.html' %}
{% block title %}Q13 - Organiser Review Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Conference Organiser Review Panel</h3>
        <a href="{% url 'q13_conference_speaker:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Author</th><th>Title</th><th>Topic</th><th>Status</th><th>Abstract</th></tr>
                </thead>
                <tbody>
                    {% for p in proposals %}
                    <tr>
                        <td class="fw-bold">{{ p.submitter.username }}</td>
                        <td>{{ p.title }}</td>
                        <td>{{ p.topic }}</td>
                        <td><span class="badge bg-secondary">{{ p.status }}</span></td>
                        <td>{{ p.abstract|truncatewords:15 }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No proposals submitted across conference tracks.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q13_conference_speaker', 'Q13: Conference Speaker Directory', m, f, v, u, a, tmpl)

def build_q14():
    m = '''from django.db import models
from django.contrib.auth.models import User

class ProduceCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Produce(models.Model):
    category = models.ForeignKey(ProduceCategory, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=100)
    farmer_name = models.CharField(max_length=100)
    price_per_unit = models.DecimalField(max_digits=6, decimal_places=2)
    stock_quantity = models.IntegerField(default=50)
    unit = models.CharField(max_length=20, default='kg')

    def __str__(self):
        return f"{self.name} (Rs. {self.price_per_unit}/{self.unit})"

class BuyerEnquiry(models.Model):
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='produce_enquiries')
    produce = models.ForeignKey(Produce, on_delete=models.CASCADE, related_name='enquiries')
    quantity = models.IntegerField(default=5)
    contact_number = models.CharField(max_length=20)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order: {self.buyer.username} for {self.quantity} {self.produce.unit} {self.produce.name}"
'''
    f = '''from django import forms
from .models import BuyerEnquiry

class BuyerEnquiryForm(forms.ModelForm):
    class Meta:
        model = BuyerEnquiry
        fields = ['produce', 'quantity', 'contact_number', 'message']
        widgets = {
            'produce': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Delivery preferences...'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import ProduceCategory, Produce, BuyerEnquiry
from .forms import BuyerEnquiryForm

def produce_list(request):
    # Session category memory
    session_cat = request.session.get('q14_produce_cat')
    cat_id = request.GET.get('cat', session_cat)

    items = Produce.objects.all().select_related('category')
    if cat_id:
        items = items.filter(category_id=cat_id)
        request.session['q14_produce_cat'] = cat_id

    categories = ProduceCategory.objects.all()
    return render(request, 'q14_produce_marketplace/list.html', {
        'items': items,
        'categories': categories,
        'selected_cat': str(cat_id) if cat_id else '',
    })

def produce_detail(request, pk):
    try:
        item = get_object_or_404(Produce, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Produce item #{pk} not found."}, status=404)
    return render(request, 'q14_produce_marketplace/detail.html', {'item': item})

@login_required
def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['produce'] = get_object_or_404(Produce, pk=pk)
    if request.method == 'POST':
        form = BuyerEnquiryForm(request.POST)
        if form.is_valid():
            enq = form.save(commit=False)
            enq.buyer = request.user
            enq.save()
            messages.success(request, f"Enquiry for {enq.quantity} {enq.produce.unit} of {enq.produce.name} placed!")
            return redirect('q14_produce_marketplace:my_enquiries')
    else:
        form = BuyerEnquiryForm(initial=initial)
    return render(request, 'q14_produce_marketplace/form.html', {'form': form, 'title': 'Place Produce Order / Enquiry'})

@login_required
def my_enquiries(request):
    enquiries = BuyerEnquiry.objects.filter(buyer=request.user).select_related('produce').order_by('-created_at')
    return render(request, 'q14_produce_marketplace/history.html', {'enquiries': enquiries})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q14_produce_marketplace'

urlpatterns = [
    path('', views.produce_list, name='list'),
    path('item/<int:pk>/', views.produce_detail, name='detail'),
    path('buy/', views.submit_enquiry, name='enquire'),
    path('buy/<int:pk>/', views.submit_enquiry, name='enquire_item'),
    path('my/', views.my_enquiries, name='my_enquiries'),
]
'''
    a = '''from django.contrib import admin
from .models import ProduceCategory, Produce, BuyerEnquiry

@admin.register(ProduceCategory)
class ProduceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Produce)
class ProduceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'farmer_name', 'price_per_unit', 'stock_quantity')

@admin.register(BuyerEnquiry)
class BuyerEnquiryAdmin(admin.ModelAdmin):
    list_display = ('buyer', 'produce', 'quantity', 'created_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q14 - Farm Produce Marketplace{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-success">Q14</span>
            <h3 class="fw-bold mb-0">Farm Produce Marketplace</h3>
            <p class="text-muted small mb-0">Direct from local farmers to consumers (session remembers chosen category).</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q14_produce_marketplace:my_enquiries' %}" class="btn btn-outline-secondary btn-sm">My Purchases</a>
            <a href="{% url 'q14_produce_marketplace:enquire' %}" class="btn btn-success btn-sm">Order Produce</a>
        </div>
    </div>
    <!-- Category Tabs -->
    <div class="d-flex flex-wrap gap-2 mb-4">
        <a href="{% url 'q14_produce_marketplace:list' %}?cat=" class="btn btn-sm {% if not selected_cat %}btn-success{% else %}btn-outline-secondary{% endif %}">All Categories</a>
        {% for c in categories %}
            <a href="{% url 'q14_produce_marketplace:list' %}?cat={{ c.id }}" class="btn btn-sm {% if selected_cat == c.id|stringformat:'s' %}btn-success{% else %}btn-outline-secondary{% endif %}">{{ c.name }}</a>
        {% endfor %}
    </div>
    <div class="row g-4">
        {% for p in items %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary-subtle text-secondary">{{ p.category.name }}</span>
                    <span class="badge bg-success">Rs. {{ p.price_per_unit }}/{{ p.unit }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ p.name }}</h5>
                    <p class="small text-muted mb-1"><i class="bi bi-person"></i> Farmer: {{ p.farmer_name }}</p>
                    <p class="small text-secondary">Stock: {{ p.stock_quantity }} {{ p.unit }} available</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q14_produce_marketplace:detail' pk=p.pk %}" class="btn btn-outline-success btn-sm">Details</a>
                    <a href="{% url 'q14_produce_marketplace:enquire_item' pk=p.pk %}" class="btn btn-success btn-sm">Enquire/Buy</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No produce listed in this category.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q14 - {{ item.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-success text-white py-3"><h5 class="mb-0">{{ item.name }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Category:</strong> <span>{{ item.category.name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Producer/Farmer:</strong> <span>{{ item.farmer_name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Price per Unit:</strong> <span class="fw-bold text-success">Rs. {{ item.price_per_unit }} per {{ item.unit }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Available Quantity:</strong> <span>{{ item.stock_quantity }} {{ item.unit }}</span></li>
                    </ul>
                    <a href="{% url 'q14_produce_marketplace:enquire_item' pk=item.pk %}" class="btn btn-success w-100">Send Enquiry / Order</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q14 - Order Produce{% endblock %}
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
                            <a href="{% url 'q14_produce_marketplace:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-success">Send Buyer Enquiry</button>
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
{% block title %}Q14 - My Enquiries{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Produce Buyer Enquiries</h3>
        <a href="{% url 'q14_produce_marketplace:list' %}" class="btn btn-success btn-sm">Produce Marketplace</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Produce</th><th>Quantity</th><th>Farmer</th><th>Contact</th><th>Date</th></tr>
                </thead>
                <tbody>
                    {% for e in enquiries %}
                    <tr>
                        <td class="fw-bold">{{ e.produce.name }}</td>
                        <td>{{ e.quantity }} {{ e.produce.unit }}</td>
                        <td>{{ e.produce.farmer_name }}</td>
                        <td>{{ e.contact_number }}</td>
                        <td>{{ e.created_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No buyer enquiries submitted.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q14_produce_marketplace', 'Q14: Farm Produce Marketplace', m, f, v, u, a, tmpl)

def build_q15():
    m = '''from django.db import models
from django.contrib.auth.models import User

class NoticeCategory(models.Model):
    name = models.CharField(max_length=100)
    badge_color = models.CharField(max_length=20, default='primary')

    def __str__(self):
        return self.name

class Notice(models.Model):
    category = models.ForeignKey(NoticeCategory, on_delete=models.CASCADE, related_name='notices')
    title = models.CharField(max_length=200)
    content = models.TextField()
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    date_posted = models.DateTimeField(auto_now_add=True)
    is_urgent = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.category.name})"
'''
    f = '''from django import forms
from .models import Notice

class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = ['category', 'title', 'content', 'is_urgent']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'is_urgent': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import NoticeCategory, Notice
from .forms import NoticeForm

def notice_list(request):
    notices = Notice.objects.all().select_related('category', 'posted_by').order_by('-is_urgent', '-date_posted')
    return render(request, 'q15_digital_noticeboard/list.html', {'notices': notices})

def notice_detail(request, pk):
    try:
        notice = get_object_or_404(Notice, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Notice #{pk} was not found."}, status=404)
    return render(request, 'q15_digital_noticeboard/detail.html', {'notice': notice})

@login_required
def publish_notice(request):
    # Staff group permission check
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Access Denied: Only staff members can publish school notices.")
    if request.method == 'POST':
        form = NoticeForm(request.POST)
        if form.is_valid():
            n = form.save(commit=False)
            n.posted_by = request.user
            n.save()
            messages.success(request, f"Notice '{n.title}' published on noticeboard!")
            return redirect('q15_digital_noticeboard:list')
    else:
        form = NoticeForm()
    return render(request, 'q15_digital_noticeboard/form.html', {'form': form, 'title': 'Publish School Notice'})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q15_digital_noticeboard'

urlpatterns = [
    path('', views.notice_list, name='list'),
    path('notice/<int:pk>/', views.notice_detail, name='detail'),
    path('publish/', views.publish_notice, name='publish'),
]
'''
    a = '''from django.contrib import admin
from .models import NoticeCategory, Notice

@admin.register(NoticeCategory)
class NoticeCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'badge_color')

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'posted_by', 'date_posted', 'is_urgent')
    list_filter = ('category', 'is_urgent')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q15 - Digital Noticeboard{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q15</span>
            <h3 class="fw-bold mb-0">Campus Digital Noticeboard</h3>
            <p class="text-muted small mb-0">Official circulars, exam dates, schedules, and urgent alerts.</p>
        </div>
        {% if user.is_staff or user.is_superuser %}
            <a href="{% url 'q15_digital_noticeboard:publish' %}" class="btn btn-primary btn-sm"><i class="bi bi-pin-angle"></i> Publish Notice (Staff)</a>
        {% endif %}
    </div>
    <div class="row g-4">
        {% for n in notices %}
        <div class="col-md-6">
            <div class="card h-100 border-0 shadow-sm {% if n.is_urgent %}border-danger border-start border-4{% endif %}">
                <div class="card-header bg-white d-flex justify-content-between align-items-center">
                    <span class="badge bg-{{ n.category.badge_color }}">{{ n.category.name }}</span>
                    {% if n.is_urgent %}<span class="badge bg-danger">URGENT</span>{% endif %}
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ n.title }}</h5>
                    <p class="text-secondary small">{{ n.content|truncatewords:25 }}</p>
                    <small class="text-muted">Posted by {{ n.posted_by.username }} &bull; {{ n.date_posted|timesince }} ago</small>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q15_digital_noticeboard:detail' pk=n.pk %}" class="btn btn-outline-primary btn-sm">Read Full Notice</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No notices currently published.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q15 - {{ notice.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3 d-flex justify-content-between">
                    <h5 class="mb-0">{{ notice.title }}</h5>
                    <span class="badge bg-{{ notice.category.badge_color }}">{{ notice.category.name }}</span>
                </div>
                <div class="card-body p-4">
                    {% if notice.is_urgent %}
                        <div class="alert alert-danger py-2 small fw-bold"><i class="bi bi-exclamation-diamond-fill me-1"></i> HIGH PRIORITY NOTICE</div>
                    {% endif %}
                    <p class="lead fs-6">{{ notice.content }}</p>
                    <hr>
                    <div class="text-muted small">
                        <strong>Published By:</strong> {{ notice.posted_by.username }} | <strong>Date:</strong> {{ notice.date_posted }}
                    </div>
                    <a href="{% url 'q15_digital_noticeboard:list' %}" class="btn btn-outline-secondary mt-3">Back to Noticeboard</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q15 - Publish Notice{% endblock %}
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
                            <a href="{% url 'q15_digital_noticeboard:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Publish Notice</button>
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
    build_app('q15_digital_noticeboard', 'Q15: Digital Noticeboard', m, f, v, u, a, tmpl)

def build_q16():
    m = '''from django.db import models
from django.contrib.auth.models import User

class WorkoutEntry(models.Model):
    ACTIVITY_CHOICES = [
        ('Running', 'Running / Jogging'),
        ('Cycling', 'Cycling'),
        ('Swimming', 'Swimming'),
        ('Gym/Weights', 'Weight Training'),
        ('Yoga', 'Yoga & Stretching'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')
    activity = models.CharField(max_length=50, choices=ACTIVITY_CHOICES)
    duration_minutes = models.IntegerField()
    calories_burned = models.IntegerField(default=150)
    workout_date = models.DateField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.activity} ({self.duration_minutes} mins)"
'''
    f = '''from django import forms
from .models import WorkoutEntry

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = WorkoutEntry
        fields = ['activity', 'duration_minutes', 'calories_burned', 'workout_date', 'notes']
        widgets = {
            'activity': forms.Select(attrs={'class': 'form-select'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control'}),
            'calories_burned': forms.NumberInput(attrs={'class': 'form-control'}),
            'workout_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import WorkoutEntry
from .forms import WorkoutForm

@login_required
def workout_list(request):
    # Ownership: User sees ONLY their own workouts
    workouts = WorkoutEntry.objects.filter(user=request.user).order_by('-workout_date')
    return render(request, 'q16_fitness_log/list.html', {'workouts': workouts})

@login_required
def workout_detail(request, pk):
    try:
        workout = get_object_or_404(WorkoutEntry, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Workout entry #{pk} was not found."}, status=404)
    # Strict ownership check
    if workout.user != request.user and not request.user.is_staff:
        return HttpResponseForbidden("Access Denied: You cannot view other members' personal workout logs.")
    return render(request, 'q16_fitness_log/detail.html', {'workout': workout})

@login_required
def log_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            w = form.save(commit=False)
            w.user = request.user
            w.save()
            messages.success(request, f"Workout '{w.activity}' recorded successfully!")
            return redirect('q16_fitness_log:list')
    else:
        form = WorkoutForm()
    return render(request, 'q16_fitness_log/form.html', {'form': form, 'title': 'Log New Workout'})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q16_fitness_log'

urlpatterns = [
    path('', views.workout_list, name='list'),
    path('workout/<int:pk>/', views.workout_detail, name='detail'),
    path('new/', views.log_workout, name='new'),
]
'''
    a = '''from django.contrib import admin
from .models import WorkoutEntry

@admin.register(WorkoutEntry)
class WorkoutEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity', 'duration_minutes', 'calories_burned', 'workout_date')
    list_filter = ('activity', 'workout_date')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q16 - Personal Fitness Log{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q16</span>
            <h3 class="fw-bold mb-0">Personal Fitness & Workout Log</h3>
            <p class="text-muted small mb-0">Strict ownership check: You only access your personal workout history.</p>
        </div>
        <a href="{% url 'q16_fitness_log:new' %}" class="btn btn-primary btn-sm"><i class="bi bi-plus"></i> Log Workout</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Date</th><th>Activity</th><th>Duration</th><th>Calories</th><th>Notes</th><th>Action</th></tr>
                </thead>
                <tbody>
                    {% for w in workouts %}
                    <tr>
                        <td>{{ w.workout_date }}</td>
                        <td class="fw-bold">{{ w.activity }}</td>
                        <td>{{ w.duration_minutes }} mins</td>
                        <td><span class="badge bg-danger">{{ w.calories_burned }} kcal</span></td>
                        <td>{{ w.notes|truncatewords:8 }}</td>
                        <td>
                            <a href="{% url 'q16_fitness_log:detail' pk=w.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No workout logs recorded yet. Start logging today!</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q16 - Workout Details{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ workout.activity }} on {{ workout.workout_date }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Duration:</strong> <span>{{ workout.duration_minutes }} Minutes</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Calories Burned:</strong> <span>{{ workout.calories_burned }} kcal</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Notes:</strong> <span>{{ workout.notes|default:"None" }}</span></li>
                    </ul>
                    <a href="{% url 'q16_fitness_log:list' %}" class="btn btn-outline-secondary">Back to Log</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q16 - Log Workout{% endblock %}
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
                            <a href="{% url 'q16_fitness_log:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Save Workout</button>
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
    build_app('q16_fitness_log', 'Q16: Personal Fitness Log', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q13()
    build_q14()
    build_q15()
    build_q16()
    print("Q13 - Q16 built.")
