from django.db import models
from django.contrib.auth.models import User

class RecipeCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    category = models.ForeignKey(RecipeCategory, on_delete=models.CASCADE, related_name='recipes')
    title = models.CharField(max_length=150)
    prep_time_minutes = models.IntegerField(default=30)
    ingredients = models.TextField()
    instructions = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.author.username}"
