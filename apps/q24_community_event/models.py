from django.db import models
from django.contrib.auth.models import User

class CommunityEvent(models.Model):
    title = models.CharField(max_length=150)
    event_date = models.DateField()
    location = models.CharField(max_length=150)
    required_volunteers = models.IntegerField(default=10)
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.event_date})"

class VolunteerSignup(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='event_signups')
    event = models.ForeignKey(CommunityEvent, on_delete=models.CASCADE, related_name='signups')
    preferred_task = models.CharField(max_length=100, default='General Coordination')
    phone_number = models.CharField(max_length=20)
    signed_up_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} for {self.event.title}"
