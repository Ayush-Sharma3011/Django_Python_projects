from django import forms
from .models import VolunteerRegistration

class VolunteerForm(forms.ModelForm):
    class Meta:
        model = VolunteerRegistration
        fields = ['drive', 'blood_group', 'phone', 'is_first_time']
        widgets = {
            'drive': forms.Select(attrs={'class': 'form-select'}),
            'blood_group': forms.Select(attrs={'class': 'form-select'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact phone'}),
            'is_first_time': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
