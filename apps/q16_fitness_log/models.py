from django.db import models
from django.contrib.auth.models import User

class WorkoutEntry(models.Model):
    ACTIVITY_CHOICES = [
        ('Running', 'Running / Jogging'),
        ('Cycling', 'Cycling'),
        ('Swimming', 'Swimming'),
        ('Gym/Weights', 'Weight Training'),
        ('Yoga', 'Yoga & Stretching'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')
    activity = models.CharField(max_length=50, choices=ACTIVITY_CHOICES)
    duration_minutes = models.IntegerField()
    calories_burned = models.IntegerField(default=150)
    workout_date = models.DateField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.activity} ({self.duration_minutes} mins)"
