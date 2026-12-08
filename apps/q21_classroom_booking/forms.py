from django import forms
from .models import RoomBooking

class RoomBookingForm(forms.ModelForm):
    class Meta:
        model = RoomBooking
        fields = ['classroom', 'booking_date', 'start_time', 'end_time', 'purpose']
        widgets = {
            'classroom': forms.Select(attrs={'class': 'form-select'}),
            'booking_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 02:00 PM'}),
            'end_time': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 04:00 PM'}),
            'purpose': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Study group / Project discussion'}),
        }
