from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['menu_item', 'rating', 'comments']
        widgets = {
            'menu_item': forms.Select(attrs={'class': 'form-select'}),
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'comments': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Share your food review...'}),
        }

    def clean_comments(self):
        c = self.cleaned_data.get('comments', '').strip()
        if len(c) < 5:
            raise forms.ValidationError("Comments must be at least 5 characters long.")
        return c
