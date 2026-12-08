from django.db import models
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
