from django import forms
from .models import RoomRequest

class RoomRequestForm(forms.ModelForm):
    class Meta:
        model = RoomRequest
        fields = ['room_type', 'student_roll', 'semester', 'warden_remarks']
        labels = {
            'warden_remarks': 'Special Accommodation Notes / Health Needs',
        }
        widgets = {
            'room_type': forms.Select(attrs={'class': 'form-select'}),
            'student_roll': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 12405678'}),
            'semester': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Spring 2027'}),
            'warden_remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Any dietary/medical notes...'}),
        }

    def clean_student_roll(self):
        roll = self.cleaned_data.get('student_roll', '').strip()
        if len(roll) < 4:
            raise forms.ValidationError("Please provide a valid Student Roll Number.")
        return roll
