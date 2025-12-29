from django import forms
from .models import UserMovieData

class UserMovieDataForm(forms.ModelForm):
    class Meta:
        model = UserMovieData
        fields = ['rating', 'is_favorite', 'watch_later']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'is_favorite': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'watch_later': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }