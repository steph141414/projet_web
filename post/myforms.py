from django.forms import ModelForm
from django import forms
from .models import tip

class ContactForm(ModelForm):
    class Meta :
        model = tip
        fields = ('tip_title', 'tip_text', 'img_tip', 'tip_game')