from django.shortcuts import render, get_object_or_404
from post.models import tip

# Create your views here.
def index(request):
    tips=tip.objects.all()
    recherche=request.GET.get('recherche','')
    tri=request.GET.get('tri','likes_desc')
    if recherche :
        tips=tips.filter(tip_title__icontains=recherche)

    if tri=='likes_desc':
        tips=tips.order_by('-nb_votes')
    elif tri=='likes_asc':
        tips=tips.order_by('nb_votes')
    elif tri=='date_desc':
        tips=tips.order_by('-publication_date')
    elif tri=='date_desc':
        tips=tips.order_by('publication_date')
    
    return render(request, 'tips/index.html', { 'tips': tips , 'recherche':recherche, 'tri':tri})

def detail_tip(request, id):
    tip2=get_object_or_404(tip, id=id)
    return render(request, 'tips/detail_tip.html', { 'tip' : tip2 })



