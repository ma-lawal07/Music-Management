# If you require forms, write them here
from django import forms
from django.contrib.auth.forms import UserCreationForm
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


class UserRegistrationForm(UserCreationForm):
    class Meta:
        model = MusicManagerUser
        fields = ['username', 'display_name', 'permission', 'password1', 'password2']



