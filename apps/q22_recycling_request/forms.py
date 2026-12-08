from django import forms
from .models import PickupRequest

class PickupRequestForm(forms.ModelForm):
    class Meta:
        model = PickupRequest
        fields = ['schedule', 'pickup_address', 'approximate_weight_kg', 'requested_date']
        widgets = {
            'schedule': forms.Select(attrs={'class': 'form-select'}),
            'pickup_address': forms.TextInput(attrs={'class': 'form-control'}),
            'approximate_weight_kg': forms.NumberInput(attrs={'class': 'form-control'}),
            'requested_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
