from django import forms
from .models import TravelPackage

class TravelPackageForm(forms.ModelForm):
    class Meta:
        model = TravelPackage
        fields = ['destination', 'title', 'duration_days', 'price', 'departure_date', 'description', 'is_active']
        widgets = {
            'destination': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'duration_days': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'departure_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
