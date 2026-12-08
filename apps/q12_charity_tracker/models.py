from django.db import models
from django.contrib.auth.models import User

class Campaign(models.Model):
    title = models.CharField(max_length=150)
    goal_amount = models.DecimalField(max_digits=10, decimal_places=2)
    raised_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    description = models.TextField()
    end_date = models.DateField()
    coordinator = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.title} (Goal: Rs. {self.goal_amount})"

    @property
    def progress_percent(self):
        if self.goal_amount > 0:
            return min(100, int((self.raised_amount / self.goal_amount) * 100))
        return 0

class Pledge(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pledges')
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name='pledges')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    message = models.TextField(blank=True)
    pledge_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} pledged Rs. {self.amount} to {self.campaign.title}"
