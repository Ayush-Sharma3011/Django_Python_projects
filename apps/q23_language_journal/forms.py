from django import forms
from .models import VocabularyEntry

class VocabularyEntryForm(forms.ModelForm):
    class Meta:
        model = VocabularyEntry
        fields = ['word', 'part_of_speech', 'level', 'meaning', 'example_sentence']
        widgets = {
            'word': forms.TextInput(attrs={'class': 'form-control'}),
            'part_of_speech': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Verb, Noun, Adjective...'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'meaning': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'example_sentence': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
