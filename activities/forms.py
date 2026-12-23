from django import forms
from .models import KindnessActivity


class KindnessActivityForm(forms.ModelForm):
    class Meta:
        model = KindnessActivity
        fields = ['title', 'description', 'category', 'activity_date', 'location_name', 'latitude', 'longitude', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Helped a neighbour carry groceries'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe your act of kindness...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'activity_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'location_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Mumbai, India (optional)'}),
            'latitude': forms.HiddenInput(attrs={'id': 'id_latitude'}),
            'longitude': forms.HiddenInput(attrs={'id': 'id_longitude'}),
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'is_public': 'Show this act on the community kindness map',
        }
