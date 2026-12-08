from django.db import models
from django.contrib.auth.models import User

class ArtistProfile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    country = models.CharField(max_length=100, default='India')

    def __str__(self):
        return self.name

class Artwork(models.Model):
    artist = models.ForeignKey(ArtistProfile, on_delete=models.CASCADE, related_name='artworks')
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    medium = models.CharField(max_length=100)
    year = models.IntegerField(default=2024)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} by {self.artist.name}"
