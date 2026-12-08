from django import forms
from .models import Paper

class PaperForm(forms.ModelForm):
    class Meta:
        model = Paper
        fields = ['title', 'journal_name', 'publication_year', 'doi_or_url', 'abstract']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'journal_name': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'doi_or_url': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'https://doi.org/...'}),
            'abstract': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
