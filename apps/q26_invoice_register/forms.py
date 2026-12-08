from django import forms
from .models import Payment

class PaymentEntryForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['invoice', 'payment_amount', 'payment_date', 'payment_method', 'notes']
        widgets = {
            'invoice': forms.Select(attrs={'class': 'form-select'}),
            'payment_amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'payment_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'payment_method': forms.Select(choices=[('Bank Transfer', 'Bank Transfer'), ('Credit Card', 'Credit Card'), ('UPI', 'UPI'), ('Cheque', 'Cheque')], attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
