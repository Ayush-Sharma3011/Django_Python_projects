from django import forms
from .models import WorkoutEntry

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = WorkoutEntry
        fields = ['activity', 'duration_minutes', 'calories_burned', 'workout_date', 'notes']
        widgets = {
            'activity': forms.Select(attrs={'class': 'form-select'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control'}),
            'calories_burned': forms.NumberInput(attrs={'class': 'form-control'}),
            'workout_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
