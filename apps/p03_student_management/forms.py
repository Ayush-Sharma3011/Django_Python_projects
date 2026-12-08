from django import forms
from .models import ManagedStudent, Department

class ManagedStudentForm(forms.ModelForm):
    class Meta:
        model = ManagedStudent
        fields = ['department', 'roll_number', 'first_name', 'last_name', 'email', 'phone', 'admission_year']
        widgets = {
            'department': forms.Select(attrs={'class': 'form-select'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 12401001'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'admission_year': forms.NumberInput(attrs={'class': 'form-control'}),
        }
