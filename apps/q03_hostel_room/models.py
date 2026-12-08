from django.db import models
from django.contrib.auth.models import User

class RoomType(models.Model):
    name = models.CharField(max_length=100)
    capacity = models.IntegerField(default=2)
    fee_per_semester = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    amenities = models.CharField(max_length=200, default='Attached Washroom, WiFi, Study Desk')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"

class RoomRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending Warden Review'),
        ('Approved', 'Approved by Warden'),
        ('Rejected', 'Rejected'),
    ]
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hostel_requests')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name='requests')
    semester = models.CharField(max_length=20, default='Fall 2026')
    student_roll = models.CharField(max_length=30)
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    warden_remarks = models.TextField(blank=True, default='')

    def __str__(self):
        return f"Req #{self.id} - {self.student.username} ({self.room_type.name})"
