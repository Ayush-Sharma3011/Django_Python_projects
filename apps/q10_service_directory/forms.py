from django import forms
from .models import ServiceAppointment

class ServiceAppointmentForm(forms.ModelForm):
    TIME_SLOTS = [
        ('09:00 AM - 11:00 AM', 'Morning (09:00 AM - 11:00 AM)'),
        ('11:30 AM - 01:30 PM', 'Noon (11:30 AM - 01:30 PM)'),
        ('02:30 PM - 04:30 PM', 'Afternoon (02:30 PM - 04:30 PM)'),
        ('05:00 PM - 07:00 PM', 'Evening (05:00 PM - 07:00 PM)'),
    ]
    time_slot = forms.ChoiceField(choices=TIME_SLOTS, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = ServiceAppointment
        fields = ['provider', 'appointment_date', 'time_slot', 'problem_notes']
        widgets = {
            'provider': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'problem_notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe issue or work needed...'}),
        }
