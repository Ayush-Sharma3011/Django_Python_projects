from generate_q03_to_q31 import build_app

def build_q25():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Animal(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=50, default='Dog')
    breed = models.CharField(max_length=100)
    age_years = models.IntegerField(default=2)
    gender = models.CharField(max_length=10, default='Male')
    description = models.TextField()
    is_adopted = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.breed})"

class AdoptionEnquiry(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='adoption_enquiries')
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='enquiries')
    applicant_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    housing_type = models.CharField(max_length=50, default='Apartment with balcony')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant_name} for {self.animal.name}"
'''
    f = '''from django import forms
from .models import AdoptionEnquiry

class AdoptionEnquiryForm(forms.ModelForm):
    class Meta:
        model = AdoptionEnquiry
        fields = ['animal', 'applicant_name', 'phone', 'housing_type', 'message']
        widgets = {
            'animal': forms.Select(attrs={'class': 'form-select'}),
            'applicant_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'housing_type': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Animal, AdoptionEnquiry
from .forms import AdoptionEnquiryForm

def animal_list(request):
    animals = Animal.objects.filter(is_adopted=False).order_by('name')
    return render(request, 'q25_pet_adoption/list.html', {'animals': animals})

def animal_detail(request, pk):
    try:
        animal = get_object_or_404(Animal, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Animal #{pk} was not found."}, status=404)
    return render(request, 'q25_pet_adoption/detail.html', {'animal': animal})

@login_required
def submit_enquiry(request, pk=None):
    initial = {}
    if pk:
        initial['animal'] = get_object_or_404(Animal, pk=pk)
    if request.method == 'POST':
        form = AdoptionEnquiryForm(request.POST)
        if form.is_valid():
            e = form.save(commit=False)
            e.user = request.user
            e.save()
            messages.success(request, f"Adoption application for {e.animal.name} submitted!")
            return redirect('q25_pet_adoption:my_enquiries')
    else:
        form = AdoptionEnquiryForm(initial=initial)
    return render(request, 'q25_pet_adoption/form.html', {'form': form, 'title': 'Submit Pet Adoption Enquiry'})

@login_required
def my_enquiries(request):
    enquiries = AdoptionEnquiry.objects.filter(user=request.user).select_related('animal')
    return render(request, 'q25_pet_adoption/history.html', {'enquiries': enquiries})

@login_required
def staff_animal_desk(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Shelter staff permission required.")
    all_animals = Animal.objects.all().order_by('is_adopted', 'name')
    return render(request, 'q25_pet_adoption/staff.html', {'animals': all_animals})

@login_required
def toggle_adopted(request, pk):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    a = get_object_or_404(Animal, pk=pk)
    a.is_adopted = not a.is_adopted
    a.save()
    messages.info(request, f"Status for {a.name} updated.")
    return redirect('q25_pet_adoption:staff')
'''
    u = '''from django.urls import path
from . import views

app_name = 'q25_pet_adoption'

urlpatterns = [
    path('', views.animal_list, name='list'),
    path('animal/<int:pk>/', views.animal_detail, name='detail'),
    path('adopt/', views.submit_enquiry, name='adopt'),
    path('adopt/<int:pk>/', views.submit_enquiry, name='adopt_animal'),
    path('my/', views.my_enquiries, name='my_enquiries'),
    path('staff/', views.staff_animal_desk, name='staff'),
    path('animal/<int:pk>/toggle/', views.toggle_adopted, name='toggle_adopted'),
]
'''
    a = '''from django.contrib import admin
from .models import Animal, AdoptionEnquiry

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'breed', 'age_years', 'gender', 'is_adopted')
    list_filter = ('species', 'is_adopted')

@admin.register(AdoptionEnquiry)
class AdoptionEnquiryAdmin(admin.ModelAdmin):
    list_display = ('applicant_name', 'animal', 'phone', 'status', 'submitted_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q25 - Pet Adoption Listings{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q25</span>
            <h3 class="fw-bold mb-0">Pet Adoption Listings</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q25_pet_adoption:staff' %}" class="btn btn-warning btn-sm">Shelter Staff Desk</a>
            <a href="{% url 'q25_pet_adoption:my_enquiries' %}" class="btn btn-outline-secondary btn-sm">My Enquiries</a>
            <a href="{% url 'q25_pet_adoption:adopt' %}" class="btn btn-primary btn-sm">Apply for Pet</a>
        </div>
    </div>
    <div class="row g-4">
        {% for a in animals %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ a.species }}</span>
                    <span class="badge bg-success">Ready for Home</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ a.name }}</h5>
                    <p class="small text-muted mb-2">{{ a.breed }} &bull; {{ a.age_years }} yrs &bull; {{ a.gender }}</p>
                    <p class="small text-secondary">{{ a.description|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q25_pet_adoption:detail' pk=a.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q25_pet_adoption:adopt_animal' pk=a.pk %}" class="btn btn-primary btn-sm">Adopt Me</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">All pets have found loving homes!</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q25 - {{ animal.name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ animal.name }} ({{ animal.species }})</h5></div>
                <div class="card-body p-4">
                    <p>{{ animal.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Breed:</strong> <span>{{ animal.breed }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Age:</strong> <span>{{ animal.age_years }} Years</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Gender:</strong> <span>{{ animal.gender }}</span></li>
                    </ul>
                    <a href="{% url 'q25_pet_adoption:adopt_animal' pk=animal.pk %}" class="btn btn-primary w-100">Submit Adoption Application</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q25 - Adoption Application{% endblock %}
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
                            <a href="{% url 'q25_pet_adoption:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Application</button>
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
{% block title %}Q25 - My Adoption Enquiries{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Adoption Applications</h3>
        <a href="{% url 'q25_pet_adoption:list' %}" class="btn btn-primary btn-sm">Available Animals</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Animal</th><th>Species</th><th>Applicant</th><th>Phone</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for e in enquiries %}
                    <tr>
                        <td class="fw-bold">{{ e.animal.name }}</td>
                        <td>{{ e.animal.species }}</td>
                        <td>{{ e.applicant_name }}</td>
                        <td>{{ e.phone }}</td>
                        <td><span class="badge bg-secondary">{{ e.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No adoption applications submitted.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'staff.html': '''{% extends 'base.html' %}
{% block title %}Q25 - Shelter Staff Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Shelter Staff Management</h3>
        <a href="{% url 'q25_pet_adoption:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Animal</th><th>Breed</th><th>Age</th><th>Status</th><th>Action</th></tr>
                </thead>
                <tbody>
                    {% for a in animals %}
                    <tr>
                        <td class="fw-bold">{{ a.name }}</td>
                        <td>{{ a.breed }}</td>
                        <td>{{ a.age_years }} yrs</td>
                        <td>{% if a.is_adopted %}<span class="badge bg-success">Adopted</span>{% else %}<span class="badge bg-warning text-dark">Available</span>{% endif %}</td>
                        <td>
                            <a href="{% url 'q25_pet_adoption:toggle_adopted' pk=a.pk %}" class="btn btn-sm btn-outline-primary">Toggle Status</a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q25_pet_adoption', 'Q25: Pet Adoption Listings', m, f, v, u, a, tmpl)

def build_q26():
    m = '''from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    billing_address = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.company_name})"

class Invoice(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='invoices')
    invoice_number = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField()
    due_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.invoice_number} - {self.customer.company_name} (Rs. {self.total_amount})"

    @property
    def paid_amount(self):
        return sum(p.payment_amount for p in self.payments.all())

    @property
    def balance_due(self):
        return max(0, self.total_amount - self.paid_amount)

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments')
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=50, default='Bank Transfer')
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Payment Rs. {self.payment_amount} for {self.invoice.invoice_number}"
'''
    f = '''from django import forms
from .models import Payment

class PaymentEntryForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['invoice', 'payment_amount', 'payment_date', 'payment_method', 'notes']
        widgets = {
            'invoice': forms.Select(attrs={'class': 'form-select'}),
            'payment_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'payment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'payment_method': forms.Select(choices=[('Bank Transfer', 'Bank Transfer'), ('Credit Card', 'Credit Card'), ('UPI', 'UPI'), ('Cheque', 'Cheque')], attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Customer, Invoice, Payment
from .forms import PaymentEntryForm

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().select_related('customer').order_by('-issue_date')
    return render(request, 'q26_invoice_register/list.html', {'invoices': invoices})

@login_required
def invoice_detail(request, pk):
    try:
        invoice = get_object_or_404(Invoice, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Invoice #{pk} was not found."}, status=404)
    payments = invoice.payments.all().order_by('-payment_date')
    return render(request, 'q26_invoice_register/detail.html', {'invoice': invoice, 'payments': payments})

@login_required
def record_payment(request, pk=None):
    # Finance staff group check
    if not (request.user.groups.filter(name='Finance').exists() or request.user.is_staff):
        return HttpResponseForbidden("Access limited to Finance staff group.")
    initial = {}
    if pk:
        initial['invoice'] = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form = PaymentEntryForm(request.POST)
        if form.is_valid():
            p = form.save()
            inv = p.invoice
            if inv.balance_due <= 0:
                inv.is_paid = True
                inv.save()
            messages.success(request, f"Payment of Rs. {p.payment_amount} recorded for {inv.invoice_number}!")
            return redirect('q26_invoice_register:detail', pk=inv.pk)
    else:
        form = PaymentEntryForm(initial=initial)
    return render(request, 'q26_invoice_register/form.html', {'form': form, 'title': 'Record Invoice Payment'})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q26_invoice_register'

urlpatterns = [
    path('', views.invoice_list, name='list'),
    path('invoice/<int:pk>/', views.invoice_detail, name='detail'),
    path('payment/new/', views.record_payment, name='payment_new'),
    path('payment/new/<int:pk>/', views.record_payment, name='payment_invoice'),
]
'''
    a = '''from django.contrib import admin
from .models import Customer, Invoice, Payment

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'company_name', 'email', 'phone')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'customer', 'total_amount', 'due_date', 'is_paid')
    list_filter = ('is_paid', 'due_date')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'payment_amount', 'payment_date', 'payment_method')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q26 - Small Business Invoices{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q26</span>
            <h3 class="fw-bold mb-0">Small Business Invoice Register</h3>
        </div>
        <a href="{% url 'q26_invoice_register:payment_new' %}" class="btn btn-primary btn-sm"><i class="bi bi-cash-stack"></i> Record Payment (Finance)</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Invoice #</th><th>Customer Company</th><th>Total Amount</th><th>Balance Due</th><th>Due Date</th><th>Status</th><th>Action</th></tr>
                </thead>
                <tbody>
                    {% for inv in invoices %}
                    <tr>
                        <td class="font-monospace fw-bold">{{ inv.invoice_number }}</td>
                        <td>{{ inv.customer.company_name }}</td>
                        <td>Rs. {{ inv.total_amount }}</td>
                        <td class="text-danger fw-bold">Rs. {{ inv.balance_due }}</td>
                        <td>{{ inv.due_date }}</td>
                        <td>{% if inv.is_paid %}<span class="badge bg-success">Paid</span>{% else %}<span class="badge bg-danger">Pending</span>{% endif %}</td>
                        <td>
                            <a href="{% url 'q26_invoice_register:detail' pk=inv.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                            <a href="{% url 'q26_invoice_register:payment_invoice' pk=inv.pk %}" class="btn btn-sm btn-outline-success">Pay</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="7" class="text-center py-4 text-muted">No invoices recorded.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q26 - {{ invoice.invoice_number }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row">
        <div class="col-md-5 mb-4">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3"><h5 class="mb-0">{{ invoice.invoice_number }}</h5></div>
                <div class="card-body">
                    <ul class="list-group list-group-flush mb-3">
                        <li class="list-group-item d-flex justify-content-between"><strong>Customer:</strong> <span>{{ invoice.customer.company_name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Contact:</strong> <span>{{ invoice.customer.email }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Total:</strong> <span class="fw-bold">Rs. {{ invoice.total_amount }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Balance Due:</strong> <span class="fw-bold text-danger">Rs. {{ invoice.balance_due }}</span></li>
                    </ul>
                    <a href="{% url 'q26_invoice_register:payment_invoice' pk=invoice.pk %}" class="btn btn-success w-100">Record Payment for this Invoice</a>
                </div>
            </div>
        </div>
        <div class="col-md-7">
            <h4 class="fw-bold mb-3">Recorded Payments</h4>
            {% for p in payments %}
            <div class="card mb-2 border-0 shadow-sm">
                <div class="card-body py-2">
                    <div class="d-flex justify-content-between">
                        <strong>{{ p.payment_date }} ({{ p.payment_method }})</strong>
                        <span class="text-success fw-bold">Rs. {{ p.payment_amount }}</span>
                    </div>
                    {% if p.notes %}<p class="small text-muted mb-0">{{ p.notes }}</p>{% endif %}
                </div>
            </div>
            {% empty %}
            <div class="alert alert-light border">No payments made against this invoice.</div>
            {% endfor %}
            <a href="{% url 'q26_invoice_register:list' %}" class="btn btn-outline-secondary btn-sm mt-3">Back to Invoices</a>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q26 - Record Payment{% endblock %}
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
                            <a href="{% url 'q26_invoice_register:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-success">Save Payment</button>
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
    build_app('q26_invoice_register', 'Q26: Small Business Invoice Register', m, f, v, u, a, tmpl)

def build_q27():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Quiz(models.Model):
    title = models.CharField(max_length=150)
    subject = models.CharField(max_length=100)
    total_questions = models.IntegerField(default=10)
    passing_score = models.IntegerField(default=6)

    def __str__(self):
        return f"{self.title} ({self.subject})"

class QuizAttempt(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    score = models.IntegerField()
    passed = models.BooleanField(default=False)
    attempted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} ({self.score}/{self.quiz.total_questions})"
'''
    f = '''from django import forms
from .models import QuizAttempt

class QuizAttemptForm(forms.ModelForm):
    class Meta:
        model = QuizAttempt
        fields = ['quiz', 'score']
        widgets = {
            'quiz': forms.Select(attrs={'class': 'form-select'}),
            'score': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Simulated Score (0-10)'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Quiz, QuizAttempt
from .forms import QuizAttemptForm

def quiz_list(request):
    quizzes = Quiz.objects.all().order_by('subject')
    return render(request, 'q27_quiz_attempt/list.html', {'quizzes': quizzes})

def quiz_detail(request, pk):
    try:
        quiz = get_object_or_404(Quiz, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Quiz #{pk} not found."}, status=404)
    return render(request, 'q27_quiz_attempt/detail.html', {'quiz': quiz})

@login_required
def take_quiz(request, pk=None):
    initial = {}
    if pk:
        initial['quiz'] = get_object_or_404(Quiz, pk=pk)
    if request.method == 'POST':
        form = QuizAttemptForm(request.POST)
        if form.is_valid():
            att = form.save(commit=False)
            att.user = request.user
            att.passed = (att.score >= att.quiz.passing_score)
            att.save()
            messages.success(request, f"Attempt recorded! Score: {att.score}/{att.quiz.total_questions}")
            return redirect('q27_quiz_attempt:my_attempts')
    else:
        form = QuizAttemptForm(initial=initial)
    return render(request, 'q27_quiz_attempt/form.html', {'form': form, 'title': 'Take Assessment Quiz'})

@login_required
def my_attempts(request):
    # Learners see only their own attempts
    attempts = QuizAttempt.objects.filter(user=request.user).select_related('quiz').order_by('-attempted_at')
    return render(request, 'q27_quiz_attempt/history.html', {'attempts': attempts})

@login_required
def instructor_review(request):
    # Instructors can review all attempts
    if not (request.user.groups.filter(name='Instructor').exists() or request.user.is_staff):
        return HttpResponseForbidden("Instructor group permission required.")
    all_attempts = QuizAttempt.objects.all().select_related('user', 'quiz').order_by('-attempted_at')
    return render(request, 'q27_quiz_attempt/instructor.html', {'attempts': all_attempts})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q27_quiz_attempt'

urlpatterns = [
    path('', views.quiz_list, name='list'),
    path('quiz/<int:pk>/', views.quiz_detail, name='detail'),
    path('take/', views.take_quiz, name='take'),
    path('take/<int:pk>/', views.take_quiz, name='take_quiz'),
    path('my/', views.my_attempts, name='my_attempts'),
    path('instructor/', views.instructor_review, name='instructor'),
]
'''
    a = '''from django.contrib import admin
from .models import Quiz, QuizAttempt

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'total_questions', 'passing_score')

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'passed', 'attempted_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q27 - Online Quizzes{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q27</span>
            <h3 class="fw-bold mb-0">Online Quiz Assessment Register</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q27_quiz_attempt:instructor' %}" class="btn btn-warning btn-sm">Instructor Review</a>
            <a href="{% url 'q27_quiz_attempt:my_attempts' %}" class="btn btn-outline-secondary btn-sm">My Attempts</a>
            <a href="{% url 'q27_quiz_attempt:take' %}" class="btn btn-primary btn-sm">Take Quiz</a>
        </div>
    </div>
    <div class="row g-4">
        {% for q in quizzes %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ q.subject }}</span>
                    <span class="badge bg-light text-muted border">{{ q.total_questions }} Questions</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ q.title }}</h5>
                    <p class="small text-muted mb-2">Passing Threshold: {{ q.passing_score }} correct</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q27_quiz_attempt:detail' pk=q.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q27_quiz_attempt:take_quiz' pk=q.pk %}" class="btn btn-primary btn-sm">Attempt Quiz</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No quizzes available.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q27 - {{ quiz.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ quiz.title }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Subject:</strong> <span>{{ quiz.subject }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Total Questions:</strong> <span>{{ quiz.total_questions }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Passing Mark:</strong> <span>{{ quiz.passing_score }}</span></li>
                    </ul>
                    <a href="{% url 'q27_quiz_attempt:take_quiz' pk=quiz.pk %}" class="btn btn-primary w-100">Start Attempt</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q27 - Take Quiz{% endblock %}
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
                            <a href="{% url 'q27_quiz_attempt:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Answers</button>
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
{% block title %}Q27 - My Quiz Attempts{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Assessment Attempts</h3>
        <a href="{% url 'q27_quiz_attempt:list' %}" class="btn btn-primary btn-sm">Quizzes</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Quiz</th><th>Score</th><th>Result</th><th>Attempt Date</th></tr>
                </thead>
                <tbody>
                    {% for a in attempts %}
                    <tr>
                        <td class="fw-bold">{{ a.quiz.title }}</td>
                        <td>{{ a.score }} / {{ a.quiz.total_questions }}</td>
                        <td>{% if a.passed %}<span class="badge bg-success">Passed</span>{% else %}<span class="badge bg-danger">Failed</span>{% endif %}</td>
                        <td>{{ a.attempted_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">No quiz attempts recorded.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'instructor.html': '''{% extends 'base.html' %}
{% block title %}Q27 - Instructor Review Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Instructor All-Attempts Review</h3>
        <a href="{% url 'q27_quiz_attempt:list' %}" class="btn btn-outline-secondary btn-sm">Student View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Student</th><th>Quiz</th><th>Score</th><th>Status</th><th>Timestamp</th></tr>
                </thead>
                <tbody>
                    {% for a in attempts %}
                    <tr>
                        <td class="fw-bold">{{ a.user.username }}</td>
                        <td>{{ a.quiz.title }}</td>
                        <td>{{ a.score }} / {{ a.quiz.total_questions }}</td>
                        <td>{% if a.passed %}<span class="badge bg-success">Passed</span>{% else %}<span class="badge bg-danger">Failed</span>{% endif %}</td>
                        <td class="small text-muted">{{ a.attempted_at }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No student attempts recorded.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q27_quiz_attempt', 'Q27: Online Quiz Attempt Register', m, f, v, u, a, tmpl)

def build_q28():
    m = '''from django.db import models
from django.contrib.auth.models import User

class LaundryService(models.Model):
    service_name = models.CharField(max_length=100)
    price_per_kg = models.DecimalField(max_digits=6, decimal_places=2)
    turnaround_hours = models.IntegerField(default=24)
    description = models.TextField()

    def __str__(self):
        return f"{self.service_name} (Rs. {self.price_per_kg}/kg)"

class LaundryOrder(models.Model):
    STATUS_CHOICES = [('Placed', 'Placed'), ('In Wash', 'In Wash'), ('Ready', 'Ready for Delivery'), ('Delivered', 'Delivered')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='laundry_orders')
    service = models.ForeignKey(LaundryService, on_delete=models.CASCADE, related_name='orders')
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, default=3.0)
    pickup_address = models.CharField(max_length=200)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Placed')

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} ({self.status})"

    @property
    def total_cost(self):
        return self.weight_kg * self.service.price_per_kg
'''
    f = '''from django import forms
from .models import LaundryOrder

class LaundryOrderForm(forms.ModelForm):
    class Meta:
        model = LaundryOrder
        fields = ['service', 'weight_kg', 'pickup_address']
        widgets = {
            'service': forms.Select(attrs={'class': 'form-select'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'pickup_address': forms.TextInput(attrs={'class': 'form-control'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import LaundryService, LaundryOrder
from .forms import LaundryOrderForm

def service_list(request):
    services = LaundryService.objects.all().order_by('price_per_kg')
    return render(request, 'q28_laundry_service/list.html', {'services': services})

def service_detail(request, pk):
    try:
        service = get_object_or_404(LaundryService, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Laundry service #{pk} not found."}, status=404)
    return render(request, 'q28_laundry_service/detail.html', {'service': service})

@login_required
def place_order(request, pk=None):
    initial = {}
    if pk:
        initial['service'] = get_object_or_404(LaundryService, pk=pk)
    if request.method == 'POST':
        form = LaundryOrderForm(request.POST)
        if form.is_valid():
            o = form.save(commit=False)
            o.user = request.user
            o.save()
            messages.success(request, f"Laundry order #{o.id} placed successfully!")
            return redirect('q28_laundry_service:my_orders')
    else:
        form = LaundryOrderForm(initial=initial)
    return render(request, 'q28_laundry_service/form.html', {'form': form, 'title': 'Place Laundry Pickup Order'})

@login_required
def my_orders(request):
    orders = LaundryOrder.objects.filter(user=request.user).select_related('service').order_by('-order_date')
    return render(request, 'q28_laundry_service/history.html', {'orders': orders})

@login_required
def staff_orders(request):
    if not (request.user.is_staff or request.user.groups.filter(name='Staff').exists()):
        return HttpResponseForbidden("Staff only.")
    all_orders = LaundryOrder.objects.all().select_related('user', 'service').order_by('-order_date')
    return render(request, 'q28_laundry_service/staff.html', {'orders': all_orders})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q28_laundry_service'

urlpatterns = [
    path('', views.service_list, name='list'),
    path('service/<int:pk>/', views.service_detail, name='detail'),
    path('order/', views.place_order, name='order'),
    path('order/<int:pk>/', views.place_order, name='order_service'),
    path('my/', views.my_orders, name='my_orders'),
    path('staff/', views.staff_orders, name='staff'),
]
'''
    a = '''from django.contrib import admin
from .models import LaundryService, LaundryOrder

@admin.register(LaundryService)
class LaundryServiceAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'price_per_kg', 'turnaround_hours')

@admin.register(LaundryOrder)
class LaundryOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'service', 'weight_kg', 'status', 'order_date')
    list_filter = ('status',)
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q28 - Laundry Service{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q28</span>
            <h3 class="fw-bold mb-0">Campus Laundry Service Portal</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q28_laundry_service:staff' %}" class="btn btn-warning btn-sm">Laundry Staff</a>
            <a href="{% url 'q28_laundry_service:my_orders' %}" class="btn btn-outline-secondary btn-sm">My Orders</a>
            <a href="{% url 'q28_laundry_service:order' %}" class="btn btn-primary btn-sm">Place Order</a>
        </div>
    </div>
    <div class="row g-4">
        {% for s in services %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ s.turnaround_hours }}h Turnaround</span>
                    <span class="badge bg-success">Rs. {{ s.price_per_kg }}/kg</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ s.service_name }}</h5>
                    <p class="small text-secondary">{{ s.description }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q28_laundry_service:detail' pk=s.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q28_laundry_service:order_service' pk=s.pk %}" class="btn btn-primary btn-sm">Book Pickup</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No services available.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q28 - {{ service.service_name }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ service.service_name }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ service.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Rate:</strong> <span class="fw-bold text-success">Rs. {{ service.price_per_kg }} / kg</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Turnaround Time:</strong> <span>{{ service.turnaround_hours }} Hours</span></li>
                    </ul>
                    <a href="{% url 'q28_laundry_service:order_service' pk=service.pk %}" class="btn btn-primary w-100">Schedule Laundry Order</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q28 - Place Order{% endblock %}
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
                            <a href="{% url 'q28_laundry_service:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Pickup</button>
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
{% block title %}Q28 - My Laundry Orders{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Laundry Orders</h3>
        <a href="{% url 'q28_laundry_service:list' %}" class="btn btn-primary btn-sm">Services</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Order #</th><th>Service</th><th>Weight</th><th>Cost</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for o in orders %}
                    <tr>
                        <td>#{{ o.id }}</td>
                        <td class="fw-bold">{{ o.service.service_name }}</td>
                        <td>{{ o.weight_kg }} kg</td>
                        <td class="text-success fw-bold">Rs. {{ o.total_cost }}</td>
                        <td><span class="badge bg-secondary">{{ o.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No laundry orders placed.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'staff.html': '''{% extends 'base.html' %}
{% block title %}Q28 - Staff Order Desk{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Laundry Staff Operations</h3>
        <a href="{% url 'q28_laundry_service:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Order #</th><th>Customer</th><th>Service</th><th>Weight</th><th>Address</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for o in orders %}
                    <tr>
                        <td>#{{ o.id }}</td>
                        <td class="fw-bold">{{ o.user.username }}</td>
                        <td>{{ o.service.service_name }}</td>
                        <td>{{ o.weight_kg }} kg</td>
                        <td>{{ o.pickup_address }}</td>
                        <td><span class="badge bg-info text-dark">{{ o.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No laundry orders logged.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q28_laundry_service', 'Q28: Laundry Service Order Portal', m, f, v, u, a, tmpl)

def build_q29():
    m = '''from django.db import models
from django.contrib.auth.models import User

class MentorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mentor_profile')
    department = models.CharField(max_length=100)
    expertise = models.CharField(max_length=200)
    office_hours = models.CharField(max_length=100, default='Mon/Wed 2-4 PM')

    def __str__(self):
        return f"Prof. {self.user.username} ({self.department})"

class MentorAppointment(models.Model):
    STATUS_CHOICES = [('Scheduled', 'Scheduled'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')]
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mentor_appointments')
    mentor = models.ForeignKey(MentorProfile, on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateField()
    time_slot = models.CharField(max_length=50)
    agenda = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Scheduled')

    def __str__(self):
        return f"{self.student.username} with {self.mentor.user.username} on {self.appointment_date}"
'''
    f = '''from django import forms
from .models import MentorAppointment

class MentorAppointmentForm(forms.ModelForm):
    class Meta:
        model = MentorAppointment
        fields = ['mentor', 'appointment_date', 'time_slot', 'agenda']
        widgets = {
            'mentor': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time_slot': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 02:30 PM'}),
            'agenda': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Discussion topic...'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import MentorProfile, MentorAppointment
from .forms import MentorAppointmentForm

def mentor_list(request):
    mentors = MentorProfile.objects.all().select_related('user')
    return render(request, 'q29_mentor_portal/list.html', {'mentors': mentors})

def mentor_detail(request, pk):
    try:
        mentor = get_object_or_404(MentorProfile, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Mentor #{pk} not found."}, status=404)
    return render(request, 'q29_mentor_portal/detail.html', {'mentor': mentor})

@login_required
def book_appointment(request, pk=None):
    initial = {}
    if pk:
        initial['mentor'] = get_object_or_404(MentorProfile, pk=pk)
    if request.method == 'POST':
        form = MentorAppointmentForm(request.POST)
        if form.is_valid():
            apt = form.save(commit=False)
            apt.student = request.user
            apt.save()
            messages.success(request, f"Appointment booked with Prof. {apt.mentor.user.username}!")
            return redirect('q29_mentor_portal:my_appointments')
    else:
        form = MentorAppointmentForm(initial=initial)
    return render(request, 'q29_mentor_portal/form.html', {'form': form, 'title': 'Request Mentor Appointment'})

@login_required
def my_appointments(request):
    appointments = MentorAppointment.objects.filter(student=request.user).select_related('mentor__user').order_by('-appointment_date')
    return render(request, 'q29_mentor_portal/history.html', {'appointments': appointments})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q29_mentor_portal'

urlpatterns = [
    path('', views.mentor_list, name='list'),
    path('mentor/<int:pk>/', views.mentor_detail, name='detail'),
    path('book/', views.book_appointment, name='book'),
    path('book/<int:pk>/', views.book_appointment, name='book_mentor'),
    path('my/', views.my_appointments, name='my_appointments'),
]
'''
    a = '''from django.contrib import admin
from .models import MentorProfile, MentorAppointment

@admin.register(MentorProfile)
class MentorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'office_hours')

@admin.register(MentorAppointment)
class MentorAppointmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'mentor', 'appointment_date', 'time_slot', 'status')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q29 - Faculty Mentors{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q29</span>
            <h3 class="fw-bold mb-0">College Mentor Appointment Portal</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q29_mentor_portal:my_appointments' %}" class="btn btn-outline-secondary btn-sm">My Appointments</a>
            <a href="{% url 'q29_mentor_portal:book' %}" class="btn btn-primary btn-sm">Book Appointment</a>
        </div>
    </div>
    <div class="row g-4">
        {% for m in mentors %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ m.department }}</span>
                    <span class="badge bg-light text-muted border">{{ m.office_hours }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">Prof. {{ m.user.username }}</h5>
                    <p class="small text-secondary mb-1"><strong>Expertise:</strong> {{ m.expertise }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q29_mentor_portal:detail' pk=m.pk %}" class="btn btn-outline-primary btn-sm">Profile</a>
                    <a href="{% url 'q29_mentor_portal:book_mentor' pk=m.pk %}" class="btn btn-primary btn-sm">Request Slot</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No mentor profiles configured.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q29 - Prof. {{ mentor.user.username }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">Prof. {{ mentor.user.username }}</h5></div>
                <div class="card-body p-4">
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Department:</strong> <span>{{ mentor.department }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Expertise:</strong> <span>{{ mentor.expertise }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Office Hours:</strong> <span>{{ mentor.office_hours }}</span></li>
                    </ul>
                    <a href="{% url 'q29_mentor_portal:book_mentor' pk=mentor.pk %}" class="btn btn-primary w-100">Request Mentorship Slot</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q29 - Book Slot{% endblock %}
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
                            <a href="{% url 'q29_mentor_portal:list' %}" class="btn btn-outline-secondary">Cancel</a>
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
{% block title %}Q29 - My Appointments{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Mentor Appointments</h3>
        <a href="{% url 'q29_mentor_portal:list' %}" class="btn btn-primary btn-sm">Mentors</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Mentor</th><th>Date</th><th>Slot</th><th>Agenda</th><th>Status</th></tr>
                </thead>
                <tbody>
                    {% for a in appointments %}
                    <tr>
                        <td class="fw-bold">Prof. {{ a.mentor.user.username }}</td>
                        <td>{{ a.appointment_date }}</td>
                        <td>{{ a.time_slot }}</td>
                        <td>{{ a.agenda|truncatewords:10 }}</td>
                        <td><span class="badge bg-secondary">{{ a.status }}</span></td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No appointments booked.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q29_mentor_portal', 'Q29: Mentor Appointment Portal', m, f, v, u, a, tmpl)

def build_q30():
    m = '''from django.db import models
from django.contrib.auth.models import User

class RecipeCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    category = models.ForeignKey(RecipeCategory, on_delete=models.CASCADE, related_name='recipes')
    title = models.CharField(max_length=150)
    prep_time_minutes = models.IntegerField(default=30)
    ingredients = models.TextField()
    instructions = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.author.username}"
'''
    f = '''from django import forms
from .models import Recipe

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['category', 'title', 'prep_time_minutes', 'ingredients', 'instructions']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'prep_time_minutes': forms.NumberInput(attrs={'class': 'form-control'}),
            'ingredients': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'instructions': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import RecipeCategory, Recipe
from .forms import RecipeForm

def recipe_list(request):
    session_cat = request.session.get('q30_recipe_cat')
    cat_id = request.GET.get('cat', session_cat)

    recipes = Recipe.objects.all().select_related('category', 'author').order_by('-created_at')
    if cat_id:
        recipes = recipes.filter(category_id=cat_id)
        request.session['q30_recipe_cat'] = cat_id

    categories = RecipeCategory.objects.all()
    return render(request, 'q30_recipe_collection/list.html', {
        'recipes': recipes,
        'categories': categories,
        'selected_cat': str(cat_id) if cat_id else '',
    })

def recipe_detail(request, pk):
    try:
        recipe = get_object_or_404(Recipe, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Recipe #{pk} was not found."}, status=404)
    return render(request, 'q30_recipe_collection/detail.html', {'recipe': recipe})

@login_required
def submit_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST)
        if form.is_valid():
            r = form.save(commit=False)
            r.author = request.user
            r.save()
            messages.success(request, f"Recipe '{r.title}' published successfully!")
            return redirect('q30_recipe_collection:detail', pk=r.pk)
    else:
        form = RecipeForm()
    return render(request, 'q30_recipe_collection/form.html', {'form': form, 'title': 'Publish New Recipe'})

@login_required
def my_recipes(request):
    recipes = Recipe.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'q30_recipe_collection/history.html', {'recipes': recipes})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q30_recipe_collection'

urlpatterns = [
    path('', views.recipe_list, name='list'),
    path('recipe/<int:pk>/', views.recipe_detail, name='detail'),
    path('new/', views.submit_recipe, name='submit'),
    path('my/', views.my_recipes, name='my_recipes'),
]
'''
    a = '''from django.contrib import admin
from .models import RecipeCategory, Recipe

@admin.register(RecipeCategory)
class RecipeCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'prep_time_minutes', 'created_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q30 - Digital Recipe Collection{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q30</span>
            <h3 class="fw-bold mb-0">Digital Recipe Collection</h3>
            <p class="text-muted small mb-0">Cooking club recipes (session remembers chosen category).</p>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q30_recipe_collection:my_recipes' %}" class="btn btn-outline-secondary btn-sm">My Recipes</a>
            <a href="{% url 'q30_recipe_collection:submit' %}" class="btn btn-primary btn-sm">Add Recipe</a>
        </div>
    </div>
    <div class="d-flex flex-wrap gap-2 mb-4">
        <a href="{% url 'q30_recipe_collection:list' %}?cat=" class="btn btn-sm {% if not selected_cat %}btn-primary{% else %}btn-outline-secondary{% endif %}">All</a>
        {% for c in categories %}
            <a href="{% url 'q30_recipe_collection:list' %}?cat={{ c.id }}" class="btn btn-sm {% if selected_cat == c.id|stringformat:'s' %}btn-primary{% else %}btn-outline-secondary{% endif %}">{{ c.name }}</a>
        {% endfor %}
    </div>
    <div class="row g-4">
        {% for r in recipes %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-secondary">{{ r.category.name }}</span>
                    <span class="badge bg-light text-muted border"><i class="bi bi-clock"></i> {{ r.prep_time_minutes }} mins</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ r.title }}</h5>
                    <p class="small text-muted mb-2">By Chef {{ r.author.username }}</p>
                    <p class="small text-secondary">{{ r.instructions|truncatewords:15 }}</p>
                </div>
                <div class="card-footer bg-light border-0">
                    <a href="{% url 'q30_recipe_collection:detail' pk=r.pk %}" class="btn btn-outline-primary btn-sm">Full Recipe</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No recipes found.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q30 - {{ recipe.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-7">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-dark text-white py-3 d-flex justify-content-between">
                    <h5 class="mb-0">{{ recipe.title }}</h5>
                    <span class="badge bg-warning text-dark">{{ recipe.prep_time_minutes }} mins</span>
                </div>
                <div class="card-body p-4">
                    <h6 class="text-muted fw-bold small">INGREDIENTS</h6>
                    <p class="lead fs-6">{{ recipe.ingredients|linebreaks }}</p>
                    <h6 class="text-muted fw-bold small mt-4">PREPARATION INSTRUCTIONS</h6>
                    <p class="lead fs-6">{{ recipe.instructions|linebreaks }}</p>
                    <hr>
                    <p class="small text-muted">Author: {{ recipe.author.username }} &bull; {{ recipe.created_at|date:"M d, Y" }}</p>
                    <a href="{% url 'q30_recipe_collection:list' %}" class="btn btn-outline-secondary">Back to Collection</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q30 - Add Recipe{% endblock %}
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
                            <a href="{% url 'q30_recipe_collection:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Publish Recipe</button>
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
{% block title %}Q30 - My Recipes{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Submitted Recipes</h3>
        <a href="{% url 'q30_recipe_collection:submit' %}" class="btn btn-primary btn-sm">Add Recipe</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Title</th><th>Category</th><th>Prep Time</th><th>Date</th></tr>
                </thead>
                <tbody>
                    {% for r in recipes %}
                    <tr>
                        <td class="fw-bold">{{ r.title }}</td>
                        <td>{{ r.category.name }}</td>
                        <td>{{ r.prep_time_minutes }} mins</td>
                        <td>{{ r.created_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">No recipes submitted yet.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q30_recipe_collection', 'Q30: Digital Recipe Collection', m, f, v, u, a, tmpl)

def build_q31():
    m = '''from django.db import models
from django.contrib.auth.models import User

class Club(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    coordinator_name = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Activity(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='activities')
    title = models.CharField(max_length=150)
    activity_date = models.DateField()
    venue = models.CharField(max_length=100)
    max_participants = models.IntegerField(default=50)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.club.name})"

class ActivityRegistration(models.Model):
    STATUS_CHOICES = [('Confirmed', 'Confirmed'), ('Waitlist', 'Waitlist')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_registrations')
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name='registrations')
    registered_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')

    def __str__(self):
        return f"{self.user.username} -> {self.activity.title}"
'''
    f = '''from django import forms
from .models import ActivityRegistration

class ActivityRegistrationForm(forms.ModelForm):
    class Meta:
        model = ActivityRegistration
        fields = ['activity']
        widgets = {
            'activity': forms.Select(attrs={'class': 'form-select'}),
        }
'''
    v = '''from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from .models import Club, Activity, ActivityRegistration
from .forms import ActivityRegistrationForm

def activity_list(request):
    activities = Activity.objects.all().select_related('club').order_by('activity_date')
    pref = request.COOKIES.get('q31_pref', '')
    return render(request, 'q31_student_activity/list.html', {'activities': activities, 'pref': pref})

def activity_detail(request, pk):
    try:
        activity = get_object_or_404(Activity, pk=pk)
    except Http404:
        return render(request, '404.html', {'error_message': f"Activity #{pk} not found."}, status=404)
    response = render(request, 'q31_student_activity/detail.html', {'activity': activity})
    response.set_cookie('q31_pref', activity.club.name, max_age=86400)
    return response

@login_required
def register_activity(request, pk=None):
    initial = {}
    if pk:
        initial['activity'] = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        form = ActivityRegistrationForm(request.POST)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            messages.success(request, f"Registered for {reg.activity.title}!")
            return redirect('q31_student_activity:my_registrations')
    else:
        form = ActivityRegistrationForm(initial=initial)
    return render(request, 'q31_student_activity/form.html', {'form': form, 'title': 'Register for Campus Activity'})

@login_required
def my_registrations(request):
    registrations = ActivityRegistration.objects.filter(user=request.user).select_related('activity__club').order_by('-registered_at')
    return render(request, 'q31_student_activity/history.html', {'registrations': registrations})

@login_required
def coordinator_panel(request):
    # Club coordinator permission check
    if not (request.user.groups.filter(name='Coordinator').exists() or request.user.is_staff):
        return HttpResponseForbidden("Coordinator group permission required.")
    all_regs = ActivityRegistration.objects.all().select_related('user', 'activity__club').order_by('-registered_at')
    return render(request, 'q31_student_activity/coordinator.html', {'registrations': all_regs})
'''
    u = '''from django.urls import path
from . import views

app_name = 'q31_student_activity'

urlpatterns = [
    path('', views.activity_list, name='list'),
    path('activity/<int:pk>/', views.activity_detail, name='detail'),
    path('register/', views.register_activity, name='register'),
    path('register/<int:pk>/', views.register_activity, name='register_activity'),
    path('my/', views.my_registrations, name='my_registrations'),
    path('coordinator/', views.coordinator_panel, name='coordinator'),
]
'''
    a = '''from django.contrib import admin
from .models import Club, Activity, ActivityRegistration

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ('name', 'coordinator_name', 'email')

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('title', 'club', 'activity_date', 'venue', 'max_participants')

@admin.register(ActivityRegistration)
class ActivityRegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity', 'status', 'registered_at')
'''
    tmpl = {
        'list.html': '''{% extends 'base.html' %}
{% block title %}Q31 - Student Activities{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <div>
            <span class="badge bg-primary">Q31</span>
            <h3 class="fw-bold mb-0">Integrated Student Activity Portal</h3>
        </div>
        <div class="d-flex gap-2">
            <a href="{% url 'q31_student_activity:coordinator' %}" class="btn btn-warning btn-sm">Coordinator Panel</a>
            <a href="{% url 'q31_student_activity:my_registrations' %}" class="btn btn-outline-secondary btn-sm">My Registrations</a>
            <a href="{% url 'q31_student_activity:register' %}" class="btn btn-primary btn-sm">Register Activity</a>
        </div>
    </div>
    {% if pref %}
        <div class="alert alert-info py-2 small mb-3">
            <i class="bi bi-cookie"></i> <strong>User Preference (Cookie):</strong> Favorite club: <code>{{ pref }}</code>.
        </div>
    {% endif %}
    <div class="row g-4">
        {% for a in activities %}
        <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
                <div class="card-header bg-white d-flex justify-content-between">
                    <span class="badge bg-primary">{{ a.club.name }}</span>
                    <span class="badge bg-light text-muted border">{{ a.activity_date }}</span>
                </div>
                <div class="card-body">
                    <h5 class="card-title fw-bold">{{ a.title }}</h5>
                    <p class="small text-muted mb-2"><i class="bi bi-geo-alt"></i> {{ a.venue }} &bull; Max {{ a.max_participants }} seats</p>
                    <p class="small text-secondary">{{ a.description|truncatewords:20 }}</p>
                </div>
                <div class="card-footer bg-light border-0 d-flex justify-content-between">
                    <a href="{% url 'q31_student_activity:detail' pk=a.pk %}" class="btn btn-outline-primary btn-sm">Details</a>
                    <a href="{% url 'q31_student_activity:register_activity' pk=a.pk %}" class="btn btn-primary btn-sm">Register</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center text-muted py-5">No activities listed.</div>
        {% endfor %}
    </div>
</div>
{% endblock %}
''',
        'detail.html': '''{% extends 'base.html' %}
{% block title %}Q31 - {{ activity.title }}{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card border-0 shadow-sm">
                <div class="card-header bg-primary text-white py-3"><h5 class="mb-0">{{ activity.title }}</h5></div>
                <div class="card-body p-4">
                    <p>{{ activity.description }}</p>
                    <ul class="list-group list-group-flush mb-4">
                        <li class="list-group-item d-flex justify-content-between"><strong>Hosting Club:</strong> <span>{{ activity.club.name }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Event Date:</strong> <span>{{ activity.activity_date }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Venue:</strong> <span>{{ activity.venue }}</span></li>
                        <li class="list-group-item d-flex justify-content-between"><strong>Capacity:</strong> <span>{{ activity.max_participants }} Participants</span></li>
                    </ul>
                    <a href="{% url 'q31_student_activity:register_activity' pk=activity.pk %}" class="btn btn-primary w-100">Sign Up for this Activity</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
''',
        'form.html': '''{% extends 'base.html' %}
{% block title %}Q31 - Register{% endblock %}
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
                            <a href="{% url 'q31_student_activity:list' %}" class="btn btn-outline-secondary">Cancel</a>
                            <button type="submit" class="btn btn-primary">Submit Registration</button>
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
{% block title %}Q31 - My Registrations{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0">My Club Activity Registrations</h3>
        <a href="{% url 'q31_student_activity:list' %}" class="btn btn-primary btn-sm">Activities</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Activity</th><th>Club</th><th>Status</th><th>Registered At</th></tr>
                </thead>
                <tbody>
                    {% for r in registrations %}
                    <tr>
                        <td class="fw-bold">{{ r.activity.title }}</td>
                        <td>{{ r.activity.club.name }}</td>
                        <td><span class="badge bg-success">{{ r.status }}</span></td>
                        <td>{{ r.registered_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="4" class="text-center py-4 text-muted">No activity registrations logged.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
''',
        'coordinator.html': '''{% extends 'base.html' %}
{% block title %}Q31 - Coordinator Panel{% endblock %}
{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
        <h3 class="fw-bold mb-0"><i class="bi bi-shield-check text-warning me-2"></i>Club Coordinator Panel</h3>
        <a href="{% url 'q31_student_activity:list' %}" class="btn btn-outline-secondary btn-sm">Public View</a>
    </div>
    <div class="card border-0 shadow-sm">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light">
                    <tr><th>Student</th><th>Activity</th><th>Club</th><th>Status</th><th>Date</th></tr>
                </thead>
                <tbody>
                    {% for r in registrations %}
                    <tr>
                        <td class="fw-bold">{{ r.user.username }}</td>
                        <td>{{ r.activity.title }}</td>
                        <td>{{ r.activity.club.name }}</td>
                        <td><span class="badge bg-secondary">{{ r.status }}</span></td>
                        <td>{{ r.registered_at }}</td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="5" class="text-center py-4 text-muted">No student registrations logged.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
'''
    }
    build_app('q31_student_activity', 'Q31: Integrated Student Activity Portal', m, f, v, u, a, tmpl)

if __name__ == '__main__':
    build_q25()
    build_q26()
    build_q27()
    build_q28()
    build_q29()
    build_q30()
    build_q31()
    print("Q25 - Q31 built successfully.")
