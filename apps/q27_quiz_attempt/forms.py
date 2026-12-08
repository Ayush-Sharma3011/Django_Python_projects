from django import forms
from .models import QuizAttempt

class QuizAttemptForm(forms.ModelForm):
    class Meta:
        model = QuizAttempt
        fields = ['quiz', 'score']
        widgets = {
            'quiz': forms.Select(attrs={'class': 'form-select'}),
            'score': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Simulated Score (0-10)'}),
        }
