from django.db import models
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
