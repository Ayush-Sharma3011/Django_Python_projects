from django.db import models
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
