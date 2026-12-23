from django import forms
from .models import CommunityPost, Comment


CATEGORY_CHOICES = [
    ('gratitude', 'Gratitude'),
    ('helping', 'Helping Others'),
    ('environment', 'Environment'),
    ('community', 'Community'),
    ('family', 'Family & Friends'),
    ('donation', 'Donation'),
    ('kindness', 'Random Kindness'),
]


class CommunityPostForm(forms.ModelForm):
    category = forms.ChoiceField(choices=CATEGORY_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = CommunityPost
        fields = ['title', 'story', 'category', 'location_name']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Give your story a title'}),
            'story': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share your kindness experience to inspire others...'}),
            'location_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City, Country (optional)'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Write a kind comment...'}),
        }
        labels = {'text': ''}
