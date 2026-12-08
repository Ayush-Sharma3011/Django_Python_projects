from django import forms
from .models import VisitBooking

class VisitBookingForm(forms.ModelForm):
    class Meta:
        model = VisitBooking
        fields = ['exhibition', 'visit_date', 'tickets_count']
        widgets = {
            'exhibition': forms.Select(attrs={'class': 'form-select'}),
            'visit_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'tickets_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
        }
