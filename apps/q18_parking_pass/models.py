from django.db import models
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
