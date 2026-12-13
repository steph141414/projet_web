from django import forms 
from .models import Answer, Commentary

class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ['answer_text']
        labels = {
            'answer_text' :''
        }

class CommentaryForm(forms.ModelForm):
    class Meta:
        model = Commentary
        fields= ['commentary_text']
        labels = {
            'commentary_text' : ''
        }




