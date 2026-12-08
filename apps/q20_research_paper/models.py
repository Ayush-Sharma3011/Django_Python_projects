from django.db import models
from django.contrib.auth.models import User

class ResearcherProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='researcher_profile')
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, default='Assistant Professor')
    research_interests = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.user.username} ({self.department})"

class Paper(models.Model):
    researcher = models.ForeignKey(ResearcherProfile, on_delete=models.CASCADE, related_name='papers')
    title = models.CharField(max_length=200)
    journal_name = models.CharField(max_length=150)
    publication_year = models.IntegerField(default=2024)
    doi_or_url = models.CharField(max_length=200, blank=True)
    abstract = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.publication_year})"
