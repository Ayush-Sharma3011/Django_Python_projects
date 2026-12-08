from django import forms
from .models import LaundryOrder

class LaundryOrderForm(forms.ModelForm):
    class Meta:
        model = LaundryOrder
        fields = ['service', 'weight_kg', 'pickup_address']
        widgets = {
            'service': forms.Select(attrs={'class': 'form-select'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
            'pickup_address': forms.TextInput(attrs={'class': 'form-control'}),
        }
