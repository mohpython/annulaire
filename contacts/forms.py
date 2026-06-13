from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            'first_name', 'last_name', 'email', 'phone', 
            'company', 'job_title', 'category', 'notes', 'avatar_color'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Jean'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Dupont'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'jean.dupont@example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '06 12 34 56 78'
            }),
            'company': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Google'
            }),
            'job_title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Développeur Python'
            }),
            'category': forms.Select(attrs={
                'class': 'form-input form-select'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Notes complémentaires...',
                'rows': 3
            }),
            'avatar_color': forms.Select(attrs={
                'class': 'form-input form-select'
            }),
        }
