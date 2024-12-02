# If you require forms, write them here
from django import forms
from .models import Albums, Songs

class AlbumForm(forms.ModelForm):
    class Meta:
        model = Albums
        fields = ['cover_image', 'title', 'description', 'artist', 'price', 'format', 'release_date', 'tracks']

class SongForm(forms.ModelForm):
    class Meta:
        model = Songs
        fields = ['title', 'length']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'length': forms.NumberInput(attrs={'class': 'form-control'}),
        }



