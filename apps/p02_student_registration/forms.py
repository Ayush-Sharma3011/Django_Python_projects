from django import forms
from .models import RegistrationSubmission

class StudentRegistrationForm(forms.ModelForm):
    COURSE_CHOICES = [
        ('', '-- Select Course --'),
        ('B.Tech CSE', 'B.Tech Computer Science and Engineering'),
        ('B.Tech IT', 'B.Tech Information Technology'),
        ('BCA', 'Bachelor of Computer Applications'),
        ('MCA', 'Master of Computer Applications'),
        ('M.Tech AI', 'M.Tech Artificial Intelligence'),
    ]
    course = forms.ChoiceField(choices=COURSE_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = RegistrationSubmission
        fields = ['name', 'email', 'age', 'course']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'student@university.edu'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age (16-60)'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 16 or age > 60):
            raise forms.ValidationError("Age must be between 16 and 60 years.")
        return age

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 3:
            raise forms.ValidationError("Name must be at least 3 characters long.")
        return name
