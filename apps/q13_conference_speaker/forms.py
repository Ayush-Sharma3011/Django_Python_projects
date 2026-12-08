from django import forms
from .models import SessionProposal

class ProposalForm(forms.ModelForm):
    class Meta:
        model = SessionProposal
        fields = ['speaker', 'title', 'topic', 'abstract']
        widgets = {
            'speaker': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'topic': forms.TextInput(attrs={'class': 'form-control'}),
            'abstract': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
