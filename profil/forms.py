from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile


class Inscription(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email")


class MaJ_Profile(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("user","nom_joueur", "biographie", "plateforme_de_jeu", "avatar","langue_parle","droit")