from django import forms
from .models import AdoptionEnquiry

class AdoptionEnquiryForm(forms.ModelForm):
    class Meta:
        model = AdoptionEnquiry
        fields = ['animal', 'applicant_name', 'phone', 'housing_type', 'message']
        widgets = {
            'animal': forms.Select(attrs={'class': 'form-select'}),
            'applicant_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'housing_type': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
