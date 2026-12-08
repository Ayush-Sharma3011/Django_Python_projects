from django.db import models
from django.contrib.auth.models import User

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Breakfast', 'Breakfast Specials'),
        ('Lunch', 'Lunch Meals'),
        ('Snacks', 'Beverages & Snacks'),
        ('Dinner', 'Dinner Combos'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    is_available = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} (Rs. {self.price})"

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cafeteria_feedbacks')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='feedbacks')
    rating = models.IntegerField(choices=[(i, f"{i} Stars") for i in range(1, 6)])
    comments = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rating}* by {self.user.username} on {self.menu_item.name}"
