from django import forms
from .models import LostReport

class LostReportForm(forms.ModelForm):
    class Meta:
        model = LostReport
        fields = ['item_name', 'category', 'description', 'last_seen_location', 'date_lost', 'contact_phone']
        widgets = {
            'item_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Blue Dell Laptop Bag'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Key identifiers, colors, brand...'}),
            'last_seen_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Central Library 2nd Floor'}),
            'date_lost': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contact phone number'}),
        }

    def clean_item_name(self):
        name = self.cleaned_data.get('item_name', '').strip()
        if len(name) < 3:
            raise forms.ValidationError("Item name must be at least 3 characters.")
        return name
