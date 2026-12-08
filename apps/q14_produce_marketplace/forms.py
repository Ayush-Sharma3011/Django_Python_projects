from django import forms
from .models import BuyerEnquiry

class BuyerEnquiryForm(forms.ModelForm):
    class Meta:
        model = BuyerEnquiry
        fields = ['produce', 'quantity', 'contact_number', 'message']
        widgets = {
            'produce': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Delivery preferences...'}),
        }
