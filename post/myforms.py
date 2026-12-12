from django.forms import ModelForm
from django import forms
from .models import tip, Game

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            return [single_file_clean(d, initial) for d in data]
        return [single_file_clean(data, initial)]

class ContactForm(ModelForm):
    images = MultipleFileField(required=False)

    class Meta:
        model = tip
        fields = ('tip_title', 'tip_text', 'tip_game')
        widgets = {
            'tip_text': forms.Textarea(attrs={
                'rows': 6,
                'cols': 50,
                'placeholder': '*Écris ton astuce ici...'
            }),
        }

class GameForm(ModelForm):
    class Meta:
        model = Game
        fields = ('game_name', 'img_game')
        labels = {
            'game_name': 'Nom du jeu*',
            'img_game': 'Image du jeu',
        }