from django.db import models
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
