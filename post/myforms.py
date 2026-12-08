from django.forms import ModelForm
from .models import tip

class ContactFormModel (ModelForm):
    class Meta :
        model = tip
        fields = ('tip_title', 'tip_text')