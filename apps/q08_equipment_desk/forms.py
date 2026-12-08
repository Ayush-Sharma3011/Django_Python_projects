from django import forms
from .models import BorrowRequest

class BorrowRequestForm(forms.ModelForm):
    class Meta:
        model = BorrowRequest
        fields = ['equipment', 'borrow_date', 'return_date', 'purpose']
        widgets = {
            'equipment': forms.Select(attrs={'class': 'form-select'}),
            'borrow_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'return_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'purpose': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Project or experiment details...'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        b_date = cleaned_data.get('borrow_date')
        r_date = cleaned_data.get('return_date')
        if b_date and r_date and r_date < b_date:
            raise forms.ValidationError("Return date cannot be earlier than borrow date.")
        return cleaned_data
