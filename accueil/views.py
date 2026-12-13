from django.shortcuts import render
from post.models import tip,Game
from django.db.models import Count

# Create your views here.

def index(request):
    jeux=Game.objects.all()
    derniers_tips=tip.objects.order_by('-publication_date')[:5]
    jeux_populaires = Game.objects.annotate(nb_tips=Count('tips')).order_by('-nb_tips')[:3]
    return render(request, 'accueil/index.html', { 'derniers_tips' : derniers_tips , 'jeux_populaires' : jeux_populaires ,'jeux':jeux})

