# If you require forms, write them here
from django import forms
from .models import Albums, Songs, MusicManagerUser

class AlbumForm(forms.ModelForm):
    class Meta:
        model = Albums
        fields = '__all__'

class SongForm(forms.ModelForm):
    class Meta:
        model = Songs
        fields = ['title', 'length']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'length': forms.NumberInput(attrs={'class': 'form-control'}),
        }
