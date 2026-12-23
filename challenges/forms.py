from django import forms
from .models import CompletedChallenge


class CompleteChallengeForm(forms.ModelForm):
    class Meta:
        model = CompletedChallenge
        fields = ['reflection', 'location_name', 'latitude', 'longitude']
        widgets = {
            'reflection': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'How did it feel? Share your experience (optional but encouraged!)...'
            }),
            'location_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Chennai, India (optional)'
            }),
            'latitude': forms.HiddenInput(attrs={'id': 'id_latitude'}),
            'longitude': forms.HiddenInput(attrs={'id': 'id_longitude'}),
        }
        labels = {
            'reflection': 'Your reflection',
            'location_name': 'Where did this happen? (optional)',
        }
