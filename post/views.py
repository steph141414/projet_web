from django.shortcuts import render
from .myforms import ContactForm

# Create your views here.

def index(request):
    return render(request, 'post/index.html')

def contact(request):
    contact_form = ContactForm()
    return render(request, 'post/contact.html', {
        'contact_form': contact_form,
        'contact_form_from_model': contact_form_from_model
        })