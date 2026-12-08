from django import forms
from .models import Pledge

class PledgeForm(forms.ModelForm):
    class Meta:
        model = Pledge
        fields = ['campaign', 'amount', 'message']
        widgets = {
            'campaign': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Amount in INR'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Encouraging message...'}),
        }

    def clean_amount(self):
        amt = self.cleaned_data.get('amount')
        if amt and amt <= 0:
            raise forms.ValidationError("Pledge amount must be greater than zero.")
        return amt
