from django.db import models
from django.contrib.auth.models import User

class FoundItem(models.Model):
    CATEGORY_CHOICES = [
        ('Electronics', 'Electronics'),
        ('Books/Notes', 'Books & Study Material'),
        ('Cards/ID', 'IDs & Cards'),
        ('Accessories', 'Accessories & Clothing'),
        ('Other', 'Other Items'),
    ]
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    location_found = models.CharField(max_length=100)
    date_found = models.DateField()
    is_claimed = models.BooleanField(default=False)
    contact_email = models.EmailField(default='lostfound@college.edu')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.location_found})"

class LostReport(models.Model):
    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('Matched', 'Matched with Found Item'),
        ('Resolved', 'Resolved/Closed'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='lost_reports')
    item_name = models.CharField(max_length=150)
    category = models.CharField(max_length=50, choices=FoundItem.CATEGORY_CHOICES)
    description = models.TextField()
    last_seen_location = models.CharField(max_length=100)
    date_lost = models.DateField()
    contact_phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Open')
    matched_item = models.ForeignKey(FoundItem, on_delete=models.SET_NULL, null=True, blank=True, related_name='matching_reports')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lost: {self.item_name} by {self.user.username}"
