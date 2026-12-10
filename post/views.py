from django.shortcuts import render, redirect
from .myforms import ContactForm
from .models import tip  

def index(request):
    if request.method == 'POST':
        contact_form = ContactForm(request.POST, request.FILES)
        if contact_form.is_valid():
            contact_form.save()
            return redirect('post')
    else:
        contact_form = ContactForm()


    return render(request, 'post/index.html', {
        'contact_form': contact_form,
        'tips': tip.objects.all(),
    })