from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'review_text']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'review_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your thoughtful critique...'}),
        }

    def clean_review_text(self):
        t = self.cleaned_data.get('review_text', '').strip()
        if len(t) < 10:
            raise forms.ValidationError("Review must be at least 10 characters long.")
        return t
