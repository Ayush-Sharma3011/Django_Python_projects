from django.db import models
from django.contrib.auth.models import User

class NoticeCategory(models.Model):
    name = models.CharField(max_length=100)
    badge_color = models.CharField(max_length=20, default='primary')

    def __str__(self):
        return self.name

class Notice(models.Model):
    category = models.ForeignKey(NoticeCategory, on_delete=models.CASCADE, related_name='notices')
    title = models.CharField(max_length=200)
    content = models.TextField()
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    date_posted = models.DateTimeField(auto_now_add=True)
    is_urgent = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.category.name})"
