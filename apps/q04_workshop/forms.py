from django import forms
from .models import Registration

class WorkshopRegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['phone']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your contact number'}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if len(phone) < 8:
            raise forms.ValidationError("Please provide a valid phone number.")
        return phone
