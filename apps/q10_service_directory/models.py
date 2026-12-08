from django.db import models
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
