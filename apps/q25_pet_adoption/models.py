from django.db import models
from django.contrib.auth.models import User

class Animal(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=50, default='Dog')
    breed = models.CharField(max_length=100)
    age_years = models.IntegerField(default=2)
    gender = models.CharField(max_length=10, default='Male')
    description = models.TextField()
    is_adopted = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.breed})"

class AdoptionEnquiry(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Approved', 'Approved'), ('Rejected', 'Rejected')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='adoption_enquiries')
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='enquiries')
    applicant_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    housing_type = models.CharField(max_length=50, default='Apartment with balcony')
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant_name} for {self.animal.name}"
