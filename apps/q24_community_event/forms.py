from django import forms
from .models import VolunteerSignup

class VolunteerSignupForm(forms.ModelForm):
    class Meta:
        model = VolunteerSignup
        fields = ['event', 'preferred_task', 'phone_number']
        widgets = {
            'event': forms.Select(attrs={'class': 'form-select'}),
            'preferred_task': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Registration Desk, Refreshments'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        }
