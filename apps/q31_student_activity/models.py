from django.db import models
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
