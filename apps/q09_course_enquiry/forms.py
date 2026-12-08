from django import forms
from .models import CourseEnquiry

class CourseEnquiryForm(forms.ModelForm):
    class Meta:
        model = CourseEnquiry
        fields = ['course', 'name', 'email', 'phone', 'message']
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Your questions regarding syllabus, timings, etc.'}),
        }
