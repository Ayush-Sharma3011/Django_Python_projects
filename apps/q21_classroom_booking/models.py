from django.db import models
from django.contrib.auth.models import User

class Classroom(models.Model):
    room_number = models.CharField(max_length=20, unique=True)
    building = models.CharField(max_length=100)
    seating_capacity = models.IntegerField(default=40)
    has_projector = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room_number} ({self.building})"

class RoomBooking(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='room_bookings')
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='bookings')
    booking_date = models.DateField()
    start_time = models.CharField(max_length=20, default='10:00 AM')
    end_time = models.CharField(max_length=20, default='12:00 PM')
    purpose = models.CharField(max_length=200, default='Group Study Session')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.classroom.room_number} by {self.user.username} on {self.booking_date}"
