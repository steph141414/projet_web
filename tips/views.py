from django.shortcuts import render, get_object_or_404
from post.models import tip

# Create your views here.
def index(request):
    tips=tip.objects.all()
    tips_sorted_likes=tips.order_by('-nb_votes')
    return render(request, 'tips/index.html', { 'tips': tips_sorted_likes})

def detail_tip(request, id):
    tip2=get_object_or_404(tip, id=id)
    return render(request, 'tips/detail_tip.html', { 'tip' : tip2 })