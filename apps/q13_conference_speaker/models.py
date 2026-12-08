from django.db import models
from django.contrib.auth.models import User

class Speaker(models.Model):
    name = models.CharField(max_length=100)
    organization = models.CharField(max_length=150)
    topic_expertise = models.CharField(max_length=100)
    bio = models.TextField()
    email = models.EmailField()

    def __str__(self):
        return f"{self.name} ({self.organization})"

class SessionProposal(models.Model):
    STATUS_CHOICES = [('Submitted', 'Submitted'), ('Accepted', 'Accepted'), ('Under Review', 'Under Review'), ('Rejected', 'Rejected')]
    submitter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proposals')
    speaker = models.ForeignKey(Speaker, on_delete=models.SET_NULL, null=True, blank=True, related_name='proposals')
    title = models.CharField(max_length=200)
    topic = models.CharField(max_length=100)
    abstract = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Submitted')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.submitter.username}"
