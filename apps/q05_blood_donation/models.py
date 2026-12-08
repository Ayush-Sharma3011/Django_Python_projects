from django.db import models
from django.contrib.auth.models import User

class DonationDrive(models.Model):
    title = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    drive_date = models.DateField()
    blood_group_needed = models.CharField(max_length=50, default='All Groups (A+, B+, O+, AB+)')
    contact_phone = models.CharField(max_length=20)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.drive_date})"

class VolunteerRegistration(models.Model):
    BLOOD_GROUPS = [('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('O+', 'O+'), ('O-', 'O-'), ('AB+', 'AB+'), ('AB-', 'AB-')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blood_drives')
    drive = models.ForeignKey(DonationDrive, on_delete=models.CASCADE, related_name='volunteers')
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUPS)
    phone = models.CharField(max_length=15)
    is_first_time = models.BooleanField(default=False)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.blood_group}) -> {self.drive.title}"
