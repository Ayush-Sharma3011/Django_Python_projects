from django import forms
from .models import MentorAppointment

class MentorAppointmentForm(forms.ModelForm):
    class Meta:
        model = MentorAppointment
        fields = ['mentor', 'appointment_date', 'time_slot', 'agenda']
        widgets = {
            'mentor': forms.Select(attrs={'class': 'form-select'}),
            'appointment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time_slot': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 02:30 PM'}),
            'agenda': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Discussion topic...'}),
        }
