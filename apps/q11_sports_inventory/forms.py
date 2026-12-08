from django import forms
from .models import MaintenanceCheck

class MaintenanceCheckForm(forms.ModelForm):
    class Meta:
        model = MaintenanceCheck
        fields = ['equipment', 'check_date', 'performed_by', 'status', 'notes']
        widgets = {
            'equipment': forms.Select(attrs={'class': 'form-select'}),
            'check_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'performed_by': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(choices=[('Operational', 'Operational'), ('Repairs Needed', 'Repairs Needed'), ('Condemned', 'Condemned')], attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
