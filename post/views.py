from django.shortcuts import render, redirect
from .myforms import ContactForm, GameForm
from .models import tip, TipImage  

def index(request):
    if request.method == 'POST':
        contact_form = ContactForm(request.POST, request.FILES)
        fichiers = request.FILES.getlist('images')
        if contact_form.is_valid():
            nouveau_tip = contact_form.save(commit=False)
            if request.user.is_authenticated and hasattr(request.user, 'profile'):
                nouveau_tip.profile = request.user.profile
            if fichiers:
                nouveau_tip.img_tip = fichiers[0]
            nouveau_tip.save()

            for fichier in fichiers:
                TipImage.objects.create(tip=nouveau_tip, image=fichier)

            return redirect('post')
    else:
        contact_form = ContactForm()

    return render(request, 'post/index.html', {
        'contact_form': contact_form,
        'tips': tip.objects.all(),
    })

def add_game(request):
    if request.method == 'POST':
        game_form = GameForm(request.POST, request.FILES)
        if game_form.is_valid():
            game_form.save()
            return redirect('post')
    else:
        game_form = GameForm()

    return render(request, 'post/add_game.html', {
        'game_form': game_form,
    })