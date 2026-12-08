from django import forms
from .models import ActivityRegistration

class ActivityRegistrationForm(forms.ModelForm):
    class Meta:
        model = ActivityRegistration
        fields = ['activity']
        widgets = {
            'activity': forms.Select(attrs={'class': 'form-select'}),
        }
