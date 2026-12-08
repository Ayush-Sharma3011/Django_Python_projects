from django.db import models
from django.contrib.auth.models import User

class VocabularyEntry(models.Model):
    LEVEL_CHOICES = [('Beginner', 'Beginner'), ('Intermediate', 'Intermediate'), ('Advanced', 'Advanced')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vocab_entries')
    word = models.CharField(max_length=100)
    part_of_speech = models.CharField(max_length=50, default='Noun')
    meaning = models.TextField()
    example_sentence = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='Intermediate')
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.word} ({self.part_of_speech})"
