from django import forms
from .models import ParkingPassRequest

class ParkingPassRequestForm(forms.ModelForm):
    class Meta:
        model = ParkingPassRequest
        fields = ['zone', 'vehicle_number', 'vehicle_type', 'duration_months']
        widgets = {
            'zone': forms.Select(attrs={'class': 'form-select'}),
            'vehicle_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. DL-01-AB-1234'}),
            'vehicle_type': forms.Select(choices=[('2-Wheeler Bike', '2-Wheeler Bike'), ('4-Wheeler Car', '4-Wheeler Car')], attrs={'class': 'form-select'}),
            'duration_months': forms.NumberInput(attrs={'class': 'form-control'}),
        }
